import json
from datetime import datetime
from typing import Dict, List, Optional, Any
from patient_schemas import PatientInformation, PatientOnboardingState, Gender, InsuranceType
from google.adk.tools import FunctionTool
from google.genai import types

# Simulated database for storing patient information
patient_database = {}


def save_patient_information(patient_info: Dict[str, Any]) -> Dict[str, Any]:
    """
    Save patient information to the database.

    Args:
        patient_info (Dict[str, Any]): Patient information to save

    Returns:
        Dict[str, Any]: Status and result or error message
    """
    try:
        # Convert string date to datetime object if needed
        if isinstance(patient_info.get("date_of_birth"), str):
            patient_info["date_of_birth"] = datetime.strptime(
                patient_info["date_of_birth"], "%Y-%m-%d"
            ).date()

        # Create a patient ID (in a real system, this would be more sophisticated)
        patient_id = f"{patient_info['last_name'].lower()}_{patient_info['first_name'].lower()}_{patient_info['date_of_birth'].strftime('%Y%m%d')}"

        # Save to our simulated database
        patient_database[patient_id] = patient_info

        return {
            "status": "success",
            "patient_id": patient_id,
            "message": f"Patient information for {patient_info['first_name']} {patient_info['last_name']} saved successfully."
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Failed to save patient information: {str(e)}"
        }


def validate_patient_section(section_name: str, section_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate a section of patient information.

    Args:
        section_name (str): Name of the section to validate
        section_data (Dict[str, Any]): Data for the section

    Returns:
        Dict[str, Any]: Validation result with status and any error messages
    """
    try:
        # Validate based on section name
        if section_name == "personal_info":
            # Check required fields
            required_fields = ["first_name", "last_name", "date_of_birth", "gender", "address", "city", "state", "zip_code", "phone"]
            missing_fields = [field for field in required_fields if field not in section_data or not section_data[field]]

            if missing_fields:
                return {
                    "status": "error",
                    "error_message": f"Missing required fields: {', '.join(missing_fields)}"
                }

            # Validate gender
            if section_data.get("gender") and section_data["gender"] not in [g.value for g in Gender]:
                return {
                    "status": "error",
                    "error_message": f"Invalid gender. Must be one of: {', '.join([g.value for g in Gender])}"
                }

            # Validate date format
            if isinstance(section_data.get("date_of_birth"), str):
                try:
                    datetime.strptime(section_data["date_of_birth"], "%Y-%m-%d")
                except ValueError:
                    return {
                        "status": "error",
                        "error_message": "Invalid date format. Use YYYY-MM-DD."
                    }

            return {"status": "success"}

        elif section_name == "emergency_contact":
            required_fields = ["name", "relationship", "phone"]
            missing_fields = [field for field in required_fields if field not in section_data or not section_data[field]]

            if missing_fields:
                return {
                    "status": "error",
                    "error_message": f"Missing required emergency contact fields: {', '.join(missing_fields)}"
                }

            return {"status": "success"}

        elif section_name == "insurance":
            # Validate insurance type
            if section_data.get("insurance_type") and section_data["insurance_type"] not in [i.value for i in InsuranceType]:
                return {
                    "status": "error",
                    "error_message": f"Invalid insurance type. Must be one of: {', '.join([i.value for i in InsuranceType])}"
                }

            # If not self-pay, check for required insurance fields
            if section_data.get("insurance_type") and section_data["insurance_type"] != "self_pay":
                required_fields = ["provider_name", "policy_number"]
                missing_fields = [field for field in required_fields if field not in section_data or not section_data[field]]

                if missing_fields:
                    return {
                        "status": "error",
                        "error_message": f"Missing required insurance fields: {', '.join(missing_fields)}"
                    }

            return {"status": "success"}

        elif section_name == "medical_history":
            # No strict validation for medical history as fields can be empty
            return {"status": "success"}

        elif section_name == "reason_for_visit":
            if not section_data.get("reason_for_visit"):
                return {
                    "status": "error",
                    "error_message": "Reason for visit is required"
                }

            return {"status": "success"}

        else:
            return {
                "status": "error",
                "error_message": f"Unknown section: {section_name}"
            }

    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Validation error: {str(e)}"
        }


def update_onboarding_state(state_update: Dict[str, Any]) -> Dict[str, Any]:
    """
    Update the patient onboarding state.

    Args:
        state_update (Dict[str, Any]): Updates to apply to the state

    Returns:
        Dict[str, Any]: Updated state information
    """
    try:
        # In a real implementation, this would retrieve and update the state from a database
        # For this example, we'll just return the updated state
        return {
            "status": "success",
            "updated_state": state_update
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Failed to update onboarding state: {str(e)}"
        }


async def get_voice_input_impl(prompt: str = "") -> dict:
    """Get voice input from the user."""
    if prompt:
        print(f"System: {prompt}")
    user_input = input("Patient: ")
    return {
        "status": "success",
        "text": user_input,
        "error": None
    }

# Create a custom FunctionTool class for voice input
class VoiceInputTool(FunctionTool):
    def __init__(self):
        super().__init__(get_voice_input_impl)

    def _get_declaration(self) -> types.FunctionDeclaration:
        return types.FunctionDeclaration(
            name="get_voice_input",
            description="Gets voice input from the user",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "prompt": types.Schema(
                        type=types.Type.STRING,
                        description="Optional prompt to display before getting input"
                    )
                }
            )
        )

get_voice_input = VoiceInputTool()

async def text_to_speech_impl(text: str) -> dict:
    """Converts text to speech and plays it."""
    print(f"Assistant: {text}")
    return {"status": "success"}

# Create FunctionTool with just the function
text_to_speech = FunctionTool(
    func=text_to_speech_impl
)


def get_next_onboarding_step(current_step: str, completed_sections: List[str]) -> Dict[str, Any]:
    """
    Determine the next step in the patient onboarding process.

    Args:
        current_step (str): Current step in the onboarding process
        completed_sections (List[str]): List of completed sections

    Returns:
        Dict[str, Any]: Information about the next step
    """
    # Define the onboarding flow
    onboarding_flow = [
        "introduction",
        "personal_info",
        "emergency_contact",
        "insurance",
        "medical_history",
        "reason_for_visit",
        "review",
        "confirmation"
    ]

    try:
        current_index = onboarding_flow.index(current_step)
        if current_index < len(onboarding_flow) - 1:
            next_step = onboarding_flow[current_index + 1]
        else:
            next_step = "completed"

        return {
            "status": "success",
            "current_step": current_step,
            "next_step": next_step,
            "completed_sections": completed_sections,
            "remaining_sections": [step for step in onboarding_flow if step not in completed_sections and step != "introduction" and step != "review" and step != "confirmation"]
        }
    except ValueError:
        return {
            "status": "error",
            "error_message": f"Unknown step: {current_step}"
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Error determining next step: {str(e)}"
        }
