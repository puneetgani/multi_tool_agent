# Voice-Assisted Patient Onboarding Agent

This project implements a voice-assisted AI agent for patient onboarding using the Google Agent Development Kit (ADK). The agent guides patients through the intake process using natural conversation, making the experience more accessible and user-friendly.

## Features

- **Voice-assisted interaction**: Natural conversation flow for patient intake using Google's Speech-to-Text and Text-to-Speech APIs
- **Comprehensive data collection**: Gathers all necessary patient information
- **Specialized sub-agents**: Dedicated agents for medical history and insurance
- **Data validation**: Validates patient information as it's collected
- **Step-by-step guidance**: Walks patients through each section of the onboarding process
- **HIPAA-aware design**: Built with privacy and compliance considerations
- **Real-time voice processing**: Converts patient speech to text and agent responses to speech

## Project Structure

- `patient_schemas.py`: Data models for patient information
- `patient_tools.py`: Tools for collecting and processing patient data
- `patient_onboarding_agent.py`: Main agent implementation
- `voice_services.py`: Integration with Google's Speech-to-Text and Text-to-Speech APIs
- `run_agent.py`: Script to run the agent with voice interaction
- `README.md`: Documentation

## Prerequisites

- Python 3.8+
- Google ADK (Agent Development Kit)
- Google Cloud account with Gemini API access
- Google Cloud Speech-to-Text API enabled
- Google Cloud Text-to-Speech API enabled
- PyAudio (for microphone access)
- A microphone and speakers/headphones

## Installation

1. Clone this repository:
   ```
   git clone https://github.com/yourusername/patient-onboarding-agent.git
   cd patient-onboarding-agent
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up Google Cloud credentials:
   ```
   export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/credentials.json"
   ```

4. Enable the required Google Cloud APIs:
   - Navigate to the [Google Cloud Console](https://console.cloud.google.com/)
   - Enable the Speech-to-Text API
   - Enable the Text-to-Speech API
   - Ensure your service account has access to these APIs

## Usage

Run the agent:

```
python run_agent.py
```

The script will:
1. Start the patient onboarding agent
2. Convert the initial greeting to speech and play it
3. In demonstration mode, use a predefined patient input
4. In live mode (when `demo_mode = False`), record audio from your microphone, transcribe it, and use it as patient input
5. Process the patient input through the agent
6. Convert the agent's response to speech and play it

In a production environment, you would enhance this with:
- A continuous conversation loop for ongoing interaction
- A user interface (web, mobile, or kiosk)
- Secure database for storing patient information
- Integration with your Electronic Health Record (EHR) system
- More sophisticated audio handling (noise reduction, etc.)

## Extending the Agent

### Adding New Sections

To add a new section to the onboarding process:

1. Update the `PatientInformation` schema in `patient_schemas.py`
2. Add validation logic in `validate_patient_section()` in `patient_tools.py`
3. Update the onboarding flow in `get_next_onboarding_step()` in `patient_tools.py`
4. Update the agent instructions in `patient_onboarding_agent.py`

### Customizing for Your Healthcare Facility

- Modify the agent instructions to match your facility's tone and requirements
- Update the data schemas to collect facility-specific information
- Integrate with your existing systems (appointment scheduling, EHR, etc.)

## Real-World Implementation Considerations

For a production deployment, you would need to:

1. Enhance the speech-to-text and text-to-speech integration:
   - Add noise reduction and voice activity detection
   - Implement streaming for real-time transcription
   - Support multiple languages and accents
   - Optimize for medical terminology
2. Set up secure database storage for patient information
3. Implement HIPAA-compliant data handling and storage
4. Create a user interface for patients to interact with
5. Add authentication and session management
6. Implement error handling and recovery mechanisms
7. Set up monitoring and logging
8. Conduct thorough testing with diverse patient populations
9. Implement fallback mechanisms for speech recognition failures

## License

[Your License Here]

## Acknowledgements

- Google Agent Development Kit
- [Other acknowledgements]


## Data and models

Data, models, credentials, and any patient or clinical records are not included in this repository.
