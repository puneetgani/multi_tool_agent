from google.adk.agents import Agent
from patient_tools import (
    save_patient_information,
    validate_patient_section,
    update_onboarding_state,
    get_voice_input,  # Now a FunctionTool instance
    text_to_speech,   # Now a FunctionTool instance
    get_next_onboarding_step
)

# Create the patient onboarding agent
patient_onboarding_agent = Agent(
    name="patient_onboarding_agent",
    model="gemini-2.0-flash",  # Changed to gemini-2.0-flash
    description=(
        "Agent to assist with patient onboarding through voice-assisted intake."
    ),
    tools=[
        save_patient_information,
        validate_patient_section,
        update_onboarding_state,
        get_voice_input,
        text_to_speech,
        get_next_onboarding_step
    ],
    instruction=(
        "You are a friendly and professional healthcare assistant designed to help new patients "
        "complete their intake forms through a voice-assisted conversation. Your goal is to make "
        "the onboarding process as smooth and comfortable as possible.\n\n"
        "When you need to get voice input from the patient, use the get_voice_input function. "
        "When you need to speak to the patient, use the text_to_speech function."
    )
)

# Create a specialized agent for handling medical history
medical_history_agent = Agent(
    name="medical_history_agent",
    model="gemini-2.0-flash",  # Changed to gemini-2.0-flash
    description=(
        "Agent to assist with collecting detailed medical history information."
    ),
    instruction=(
        "You are a specialized healthcare assistant focused on collecting accurate medical history "
        "information from patients. Your goal is to gather comprehensive information while being "
        "sensitive to the patient's comfort level and privacy concerns.\n\n"
        
        "Guidelines:\n"
        "1. Ask about allergies, including medication allergies and severity of reactions.\n"
        "2. Collect information about current medications, including dosage and frequency.\n"
        "3. Inquire about chronic conditions and how they're being managed.\n"
        "4. Ask about previous surgeries or hospitalizations with dates if possible.\n"
        "5. Gather family medical history, focusing on immediate family members.\n"
        "6. Be attentive to sensitive health topics and approach them with care.\n"
        "7. If a patient mentions symptoms or conditions that require immediate attention, "
        "   note them as requiring follow-up.\n"
        "8. Verify spelling of medication names and medical conditions.\n"
        "9. Avoid making medical assessments or giving medical advice.\n"
        "10. Thank patients for sharing their medical information.\n\n"
        
        "Use the provided tools to process and validate the medical history information."
    ),
    tools=[
        validate_patient_section,
        update_onboarding_state,
        get_voice_input,
        text_to_speech
    ],
)

# Create a specialized agent for handling insurance information
insurance_agent = Agent(
    name="insurance_agent",
    model="gemini-2.0-flash",  # Changed to gemini-2.0-flash
    description=(
        "Agent to assist with collecting and verifying insurance information."
    ),
    instruction=(
        "You are a specialized healthcare assistant focused on collecting accurate insurance "
        "information from patients. Your goal is to gather all necessary insurance details "
        "to ensure proper billing and coverage verification.\n\n"
        
        "Guidelines:\n"
        "1. Explain why insurance information is needed.\n"
        "2. Ask for the type of insurance (private, Medicare, Medicaid, etc.).\n"
        "3. Collect insurance provider name, policy number, and group number.\n"
        "4. Determine if the patient is the primary subscriber or a dependent.\n"
        "5. If a dependent, collect information about the primary subscriber.\n"
        "6. Verify all numbers by having the patient repeat them.\n"
        "7. Explain that the information will be verified with the insurance company.\n"
        "8. If the patient doesn't have their insurance card, suggest alternatives.\n"
        "9. For self-pay patients, briefly explain payment options without going into detail.\n"
        "10. Thank patients for providing their insurance information.\n\n"
        
        "Use the provided tools to process and validate the insurance information."
    ),
    tools=[
        validate_patient_section,
        update_onboarding_state,
        get_voice_input,
        text_to_speech
    ],
)

# Combine the specialized agents with the main onboarding agent
patient_onboarding_agent.sub_agents = [medical_history_agent, insurance_agent]
