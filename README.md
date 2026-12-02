# Multi-tool patient onboarding agent

[![Python](https://img.shields.io/badge/python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)

A Google ADK agent for a patient-onboarding conversation, with microphone capture and Google Cloud speech tools.

## Overview

`run_agent.py` starts `patient_onboarding_agent`. A `GOOGLE_API_KEY` is required for the Gemini / ADK side. Speech-to-text and text-to-speech go through `voice_services.py`, which uses the Google Cloud Speech-to-Text and Text-to-Speech client libraries (Application Default Credentials, or the equivalent Cloud credentials on your machine). PyAudio records a short microphone clip during the session.

This is a compact ADK example, not a clinical product.

## Features

- Single-command launch via `python run_agent.py`
- Patient-onboarding agent and tools (`patient_onboarding_agent.py`, `patient_tools.py`, `patient_schemas.py`)
- Microphone recording with PyAudio
- Google Cloud Speech-to-Text and Text-to-Speech helpers

## Tech stack

Python, Google ADK, Pydantic, `python-dotenv`, PyAudio, `google-cloud-speech`, `google-cloud-texttospeech`. See `requirements.txt`.

## Project structure

```
.
├── run_agent.py
├── patient_onboarding_agent.py
├── patient_tools.py
├── patient_schemas.py
├── voice_services.py
├── agent.py
└── requirements.txt
```

## Setup

**Prerequisites:** Python 3, a Google AI / Gemini API key, and Google Cloud credentials that can call Speech-to-Text and Text-to-Speech (for example, Application Default Credentials). A microphone is needed for the recording helper. PyAudio may also need PortAudio installed on your system.

```bash
git clone https://github.com/puneetgani/multi_tool_agent.git
cd multi_tool_agent
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt python-dotenv
```

Create a `.env` (do not commit it):

```bash
GOOGLE_API_KEY=your_google_api_key_here
```

Configure Cloud credentials separately (for example `gcloud auth application-default login`, or the `GOOGLE_APPLICATION_CREDENTIALS` path to a key file that you keep out of git).

## Usage

```bash
python run_agent.py
```

## Data & models

No patient datasets or model weights are included. You must supply `GOOGLE_API_KEY` and Cloud credentials. Audio recorded at runtime is local and is not part of this repository.

## Disclaimer

This project is for education and demonstration only. It is **not** a medical device and is **not for clinical use**. It does not provide professional medical advice.


Created by [Puneet Gani](https://github.com/puneetgani).
