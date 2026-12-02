import asyncio
import os
import sys
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.artifacts.in_memory_artifact_service import InMemoryArtifactService
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.adk.memory.in_memory_memory_service import InMemoryMemoryService
from google.genai import types
from patient_onboarding_agent import patient_onboarding_agent
from voice_services import text_to_audio, transcribe_audio
import pyaudio
import wave
from typing import Dict, Any

# Load environment variables before any other initialization
load_dotenv()

# Verify the API key is loaded
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables")

def record_audio(output_file="patient_input.wav", seconds=5):
    """Record audio from the microphone and save to a file.

    Args:
        output_file (str): Path to save the recorded audio
        seconds (int): Number of seconds to record

    Returns:
        str: Path to the recorded audio file
    """
    chunk = 1024
    sample_format = pyaudio.paInt16
    channels = 1
    fs = 16000  # Sample rate

    p = pyaudio.PyAudio()

    print(f"Recording for {seconds} seconds...")

    stream = p.open(format=sample_format,
                    channels=channels,
                    rate=fs,
                    frames_per_buffer=chunk,
                    input=True)

    frames = []

    # Record for the specified number of seconds
    for i in range(0, int(fs / chunk * seconds)):
        data = stream.read(chunk)
        frames.append(data)

    # Stop and close the stream
    stream.stop_stream()
    stream.close()
    p.terminate()

    # Save the recorded data as a WAV file
    wf = wave.open(output_file, 'wb')
    wf.setnchannels(channels)
    wf.setsampwidth(p.get_sample_size(sample_format))
    wf.setframerate(fs)
    wf.writeframes(b''.join(frames))
    wf.close()

    print(f"Recording saved to {output_file}")
    return output_file


def play_audio(audio_content):
    """Play audio content.

    Args:
        audio_content (bytes): Audio content to play
    """
    # Save the audio content to a temporary file
    temp_file = "assistant_response.mp3"
    with open(temp_file, "wb") as f:
        f.write(audio_content)

    # Play the audio file using the system's default player
    # This is a simple approach - in a real application, you might use a library like pygame
    if sys.platform == "darwin":  # macOS
        os.system(f"afplay {temp_file}")
    elif sys.platform == "win32":  # Windows
        os.system(f"start {temp_file}")
    else:  # Linux
        os.system(f"aplay {temp_file}")


async def main():
    """Run the patient onboarding agent with voice interaction."""
    print("Starting Patient Onboarding Voice Assistant...")

    # Initialize services
    artifact_service = InMemoryArtifactService()
    session_service = InMemorySessionService()
    memory_service = InMemoryMemoryService()

    # Create a runner for the agent
    runner = Runner(
        app_name="patient_onboarding_app",
        agent=patient_onboarding_agent,
        artifact_service=artifact_service,
        session_service=session_service,
        memory_service=memory_service
    )

    # Create a new session (removed await)
    session = session_service.create_session(
        app_name="patient_onboarding_app",
        user_id="patient_user"
    )

    print(f"Session created with ID: {session.id}")
    print("Starting conversation with the patient onboarding agent...")
    print("=" * 50)

    # Initial greeting - convert to speech and play
    greeting = "Welcome to our healthcare facility! I'm your virtual assistant. "
    greeting += "I'll help you complete your patient registration through this voice-assisted intake process. "
    greeting += "Let's get started. You can speak naturally, and I'll guide you through each step."

    print("Assistant: " + greeting)

    # Convert greeting to speech and play it
    speech_result = text_to_audio(greeting)
    if speech_result["status"] == "success":
        play_audio(speech_result["audio_content"])

    # Demonstration mode - use a predefined input instead of recording
    # In a real application, you would use a continuous loop of recording and responding
    demo_mode = True

    if demo_mode:
        # Use a predefined input for demonstration
        user_input = "Hi, I'm here for my first appointment and need to register as a new patient."
        print(f"Patient: {user_input}")
    else:
        # Record audio from the microphone
        audio_file = record_audio(seconds=5)

        # Read the audio file
        with open(audio_file, "rb") as f:
            audio_content = f.read()

        # Transcribe the audio
        transcription_result = transcribe_audio(audio_content)

        if transcription_result["status"] == "success":
            user_input = transcription_result["transcription"]
            print(f"Patient: {user_input}")
        else:
            print(f"Error: {transcription_result['error_message']}")
            user_input = "Hello"

    # Run the agent with the user input
    async for event in runner.run_async(
        user_id=session.user_id,  # Add user_id parameter
        session_id=session.id,
        new_message=types.Content(  # Properly format the message
            role="user",
            parts=[types.Part(text=user_input)]
        )
    ):
        if event.content and event.content.parts:
            for part in event.content.parts:
                if hasattr(part, 'text') and part.text:
                    response_text = part.text
                    print(f"Assistant: {response_text}")

                    # Convert the response to speech and play it
                    if not demo_mode:  # Skip audio playback in demo mode
                        speech_result = text_to_audio(response_text)
                        if speech_result["status"] == "success":
                            play_audio(speech_result["audio_content"])

    print("=" * 50)
    print("Demo completed. In a real implementation, this would be a continuous voice conversation.")
    print("The agent would use speech-to-text and text-to-speech services to interact with the patient.")
    print("=" * 50)

if __name__ == "__main__":
    asyncio.run(main())
