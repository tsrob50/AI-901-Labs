# AI-901: Microsoft Azure AI Fundamentals - Course Demos

Code and supporting files for the AI-901 video series and course by Travis Roberts. Use this repository to follow along with the hands-on demos as you study for the **Microsoft Certified: Azure AI Fundamentals (AI-901)** exam or start building with **Microsoft Foundry**.

If you're studying for the AI-901 certification or just getting started with Microsoft Foundry, this repository is for you.

## About the course

AI-901 is Microsoft's Azure AI Fundamentals exam. It replaced AI-900 and puts Microsoft Foundry, generative AI, and agents at the center. The exam covers two domains:

| Domain | Weight |
|---|---|
| Identify AI concepts and capabilities | 40-45% |
| Implement AI solutions by using Microsoft Foundry | 55-60% |

The series starts with concepts (how AI models work, responsible AI, and the main AI workloads) and then moves into hands-on builds in Microsoft Foundry. Each video becomes a module in the full course.

- **Take the full course:** [My Cloud Coach](https://mycloud.coach) (text lessons, cheat sheets, practice questions, and a study guide)
- **Watch the videos:** [AI-901 playlist on YouTube](https://www.youtube.com/playlist?list=PLRg-m2DkQG-s)
- **Official exam outline:** [Study guide for Exam AI-901](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901)

## What's in this repository

| Module | Topic | Demo files |
|---|---|---|
| 1 | AI-901 Explained | Concepts only |
| 2 | Responsible AI in Azure | Concepts only |
| 3 | Picking the Right AI Model | Concepts only |
| 4 | How AI Reads Text | Concepts only |
| 5 | How AI Sees and Hears | Concepts only |
| 6 | Microsoft Foundry for Beginners | Portal demos, no code |
| 7 | Build a Chat App with the Foundry SDK | [`07-build-a-chat-app`](./07-build-a-chat-app) |
| 8 | Build Your First AI Agent in Microsoft Foundry | [`08-build-your-first-agent`](./08-build-your-first-agent) |
| 9 | Add Text and Voice to Your App with Microsoft Foundry | [`09-add-text-and-voice`](./09-add-text-and-voice) |
| 10 | Add Computer Vision to Your App | [`10-add-computer-vision`](./10-add-computer-vision) |
| 11 | Extract Data from Anything with Azure Content Understanding | [`11-content-understanding`](./11-content-understanding) (sample files, portal demos, no code) |
| 12 | Build a Complete AI Information Extraction App | [`12-information-extraction-app`](./12-information-extraction-app) (uses the Module 11 sample files) |

New demo files are added as new videos are released.

## How to use this repository

This repository holds the code and sample files for the hands-on modules. It's an index of what's in each folder and what each file is used for. The prerequisites, setup steps, commands, and troubleshooting for each demo are in the matching lesson on [My Cloud Coach](https://mycloud.coach) and in the video walkthrough on [YouTube](https://www.youtube.com/playlist?list=PLRg-m2DkQG-s).

To get the files, download the repository as a zip file, or open a module folder and download the files you need.

### Using the .env.example files

The scripts read their settings, like your project endpoint and model deployment names, from a file named `.env`. Each module with code has a `.env.example` file that lists the settings that module needs, with a comment for each one.

- **VS Code for the Web:** you don't need `.env.example`. When you open VS Code for the Web from the Foundry portal, it creates a `.env` file at the root of the workspace with your project endpoint. The scripts find it automatically, because they check the module folder first and then each folder above it. If a module needs a setting that file doesn't have, such as a second deployment name, add it to that `.env` file
- **Any other editor** (for example, VS Code on your own computer):
  1. In the module folder, make a copy of `.env.example` and name it `.env`. In a terminal: `cp .env.example .env` (macOS or Linux) or `copy .env.example .env` (Windows)
  2. Open `.env` and replace each placeholder in angle brackets, such as `<resource-name>`, with your own value. Your project endpoint is on the project's overview page in the Foundry portal, and your deployment names are under **Build** > **Models**
  3. Settings marked **Optional** already show the default value the scripts use. Change one only if yours is different, such as a deployment name with a number on the end. A line that starts with `#` is turned off. Remove the `#` to use it
  4. Save the file and run the scripts from the module folder

Don't share your `.env` file or commit it to a public repository. It holds details about your Azure resources. The scripts sign in with Microsoft Entra ID, so there are no API keys in it.

Files that start with a dot, like `.env.example`, are hidden by default in Finder on macOS and in File Explorer on Windows. Press Cmd+Shift+. in Finder, or turn on **View** > **Show** > **Hidden items** in File Explorer, to see them.

## Module 7: Build a Chat App with the Foundry SDK

Four short Python scripts build a terminal chat app step by step with the Microsoft Foundry SDK (`azure-ai-projects`) and the Responses API. The app signs in with Microsoft Entra ID through `DefaultAzureCredential`, so there's no API key in the code.

| File | What it shows |
|---|---|
| `requirements.txt` | The packages: `azure-ai-projects`, `azure-identity`, and `python-dotenv` |
| `.env.example` | Settings template for editors other than VS Code for the Web |
| `01_first_call.py` | Connect to the project, send one prompt, and print the reply and token usage |
| `02_instructions.py` | Add helpdesk instructions (the system message) and test an in-scope and out-of-scope question |
| `03_chat_loop.py` | A chat loop that resends the conversation history, with a token counter and a `REMEMBER` switch to watch the model forget |
| `04_chat_streaming.py` | Let Foundry keep the history with `previous_response_id`, and stream replies as they're generated |

## Module 8: Build Your First AI Agent in Microsoft Foundry

You build an IT helpdesk agent in the Foundry portal, give it knowledge with file search, then call it from Python by name. The agent brings its own model, instructions, and tools, so the script has no model name and no instructions in it. The app signs in with Microsoft Entra ID through `DefaultAzureCredential`. Agents don't support API keys.

| File | What it shows |
|---|---|
| `agent-instructions.txt` | The agent instructions (the system message) to paste into the playground |
| `contoso-it-helpdesk-guide.txt` | A sample IT helpdesk guide for file search: Wi-Fi networks, password reset, VPN, loaner laptops, and helpdesk hours. All names and values are fictional |
| `requirements.txt` | The packages: `azure-ai-projects`, `azure-identity`, and `python-dotenv` |
| `.env.example` | Settings template for editors other than VS Code for the Web |
| `01_call_agent.py` | Send one question to the agent with an agent reference, then print the reply and the sources it used (file or web citations) |
| `02_agent_chat.py` | A chat loop that uses a conversation, so Foundry stores the history. It shows the sources for each reply and deletes the conversation when you quit |

## Module 9: Add Text and Voice to Your App with Microsoft Foundry

Four short Python scripts add text analysis and voice to the IT helpdesk app. Two scripts analyze the same three helpdesk tickets, one with a model and one with Azure Language. Two scripts answer the same recorded question, one in a single call to an audio model and one in three steps with Azure Speech. Everything signs in with Microsoft Entra ID through `DefaultAzureCredential`, so there are no API keys in the code.

VS Code for the Web runs in the cloud, so it can't use your microphone or speakers. The scripts read a recorded question from `question.wav` and save their spoken answers as WAV files you can download and play.

| File | What it shows |
|---|---|
| `requirements.txt` | The packages: `azure-ai-projects`, `azure-identity`, `python-dotenv`, `azure-ai-textanalytics` (Azure Language), and `azure-cognitiveservices-speech` (Azure Speech) |
| `.env.example` | Settings template for editors other than VS Code for the Web |
| `common.py` | Shared settings used by all four scripts. Reads `.env`, works out the Azure Language and Azure Speech endpoints from the project endpoint, and loads the tickets |
| `tickets.txt` | Three sample helpdesk tickets, separated by `---`. All names, phone numbers, and email addresses are fictional |
| `question.wav` | A short recorded question for the speech scripts (16-bit PCM, mono, 16 kHz) |
| `01_analyze_with_model.py` | Send each ticket to `gpt-5-mini` with the Responses API and structured outputs. A JSON schema returns sentiment, key phrases, category, urgency, and a one-line summary |
| `02_analyze_with_language.py` | Redact personal information (PII) and label entities with Azure Language, with a confidence score for each |
| `03_spoken_prompt.py` | Send `question.wav` to `gpt-audio-1.5` with the Chat Completions API, print the reply transcript, and save the spoken reply to `reply.wav` |
| `04_speech_app.py` | A three-step pipeline: Azure Speech transcribes `question.wav`, `gpt-5-mini` answers it, and Azure Speech saves the spoken answer to `answer.wav` with a neural voice |

## Module 10: Add Computer Vision to Your App

Three short Python scripts add vision to an app. The scenario is an insurance claims team reviewing a photo of a storm-damaged house. One script describes the photo, one generates a new image, and one does both: it reads the damage and turns the photo into a labeled repair preview. Everything signs in with Microsoft Entra ID through `DefaultAzureCredential`, so there are no API keys in the code.

Two models do the work. `gpt-5-mini` reads the photo through the Responses API, the same call as Module 7, with the image added to the prompt. `gpt-image-2.5-flare` creates and edits pictures through the Images API.

| File | What it shows |
|---|---|
| `requirements.txt` | The packages: `azure-ai-projects`, `azure-identity`, and `python-dotenv`. Same as Module 7 |
| `.env.example` | Settings template for editors other than VS Code for the Web |
| `common.py` | Shared settings used by all three scripts. Reads `.env`, creates the chat client and the image client, turns the photo into a base64 data URL, and saves images the model returns |
| `storm-damage.jpg` | A sample photo of a storm-damaged house for the scripts to read. It's AI-generated, so it isn't a real house or a real claim |
| `01_describe_image.py` | Send the photo and a question to `gpt-5-mini` with the Responses API. A JSON schema returns each damage item with its location and severity, the house number, and a one-line summary |
| `02_generate_image.py` | Send a text prompt to `gpt-image-2.5-flare` with the Images API and save the picture to `generated.png` |
| `03_vision_app.py` | The repair preview app. `gpt-5-mini` reads the photo and writes an edit instruction, `gpt-image-2.5-flare` edits the original photo, and the app saves `repair-preview-AI-generated.png` with a notice that it's a preview, not a record |

## Module 11: Extract Data from Anything with Azure Content Understanding

This module has no code. The sample files are run through Azure Content Understanding in Foundry Tools, in the Foundry portal and in Content Understanding Studio, to see what each analyzer pulls out of a document, a form, an image, a phone call, and a video. The scenario continues from Module 10: a home repair claims team working on a claim for a storm-damaged house.

All of the sample files are fictional. The companies, people, policy numbers, and the house are invented, and the photo, call, and video are AI-generated.

| File | What it is | Used with |
|---|---|---|
| `claim-form.pdf` | A homeowner claim form with checkboxes, a table of damaged items, and a signature | Document layout analyzer (`prebuilt-layout`) |
| `contractor-invoice.pdf` | A roofing contractor invoice with line items, tax, and a total | Invoice analyzer (`prebuilt-invoice`) |
| `storm-damage.jpg` | The storm-damaged house from Module 10 | Image search analyzer (`prebuilt-imageSearch`) and the custom `stormDamagePhoto` analyzer |
| `customer-call.mp3` | A first-notice-of-loss call between a claims agent and a customer, about 75 seconds | Call center analyzer (`prebuilt-callCenter`) and audio search analyzer (`prebuilt-audioSearch`) |
| `inspection-walkthrough.mp4` | An adjuster's narrated walkthrough of the house, about 60 seconds | Video search analyzer (`prebuilt-videoSearch`) |
| `storm-damage-photo-schema.json` | The field schema for the custom image analyzer (DamageType, Severity, SafetyHazardVisible, and DamageDescription), ready to import | The custom `stormDamagePhoto` analyzer in Content Understanding Studio |

The Module 12 scripts read these sample files from this folder, so keep them here.

## Module 12: Build a Complete AI Information Extraction App

Three short Python scripts turn the Module 11 portal demos into code with the Azure Content Understanding client library (`azure-ai-contentunderstanding`). The last script is a claim intake app: it sends all five claim files to the right analyzers, builds one claim record, flags low-confidence values for a person to review, and has a `gpt-5` deployment write a summary for the adjuster. Everything signs in with Microsoft Entra ID through `DefaultAzureCredential`, so there are no API keys in the code.

This module uses the Foundry resource, model deployments, and custom `stormDamagePhoto` analyzer from Module 11, and reads the sample files from the `11-content-understanding` folder.

| File | What it shows |
|---|---|
| `requirements.txt` | The packages: `azure-ai-contentunderstanding`, `azure-ai-projects`, `azure-identity`, and `python-dotenv` |
| `.env.example` | Settings template for editors other than VS Code for the Web |
| `common.py` | Shared settings used by all three scripts. Reads `.env`, works out the Content Understanding endpoint from the project endpoint, creates the Content Understanding client, and sends a local file to an analyzer and waits for the result |
| `01_analyze_invoice.py` | Send the contractor invoice to the invoice analyzer (`prebuilt-invoice`) and print each field with its confidence score |
| `02_analyze_media.py` | Send the photo to the custom `stormDamagePhoto` analyzer, the call to the call center analyzer (`prebuilt-callCenter`), and the video to the video search analyzer (`prebuilt-videoSearch`), and print what comes back for each |
| `03_claim_app.py` | The claim intake app. Routes each file to an analyzer, saves `claim-record.json` with a needs review list, and saves an adjuster summary from `gpt-5` as `claim-summary-AI-generated.md`, labeled as an AI-generated draft |

## Costs

The demos run in your own Azure subscription, and the models and services they use are billed per use. Check current Azure pricing before you start, and delete resources you no longer need.

You're responsible for all Azure charges from running the demos in your own subscription. Ciraltos LLC and its affiliates, including My Cloud Coach, aren't responsible for any costs you incur. See the [Disclaimer](#disclaimer).

## License

This repository uses two licenses:

- **Code** (Python scripts, `requirements.txt`, `.env.example`, and any other source or configuration files) is licensed under the [MIT License](./LICENSE-CODE).
- **All other content** (written guides, documentation, and images) is licensed under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](./LICENSE) (CC BY-NC-SA 4.0).

You're welcome to use the content for personal study, study groups, and other non-commercial learning, with credit to Travis Roberts / Ciraltos LLC. Commercial use of the course content, such as including it in paid training, requires written permission.

Copyright (c) 2026 Ciraltos LLC.

## Disclaimer

The code is provided as is, without warranty, for learning purposes. It isn't intended for production use. You run the demos in your own Azure subscription and at your own expense. Ciraltos LLC and its affiliates, including My Cloud Coach, aren't responsible for any Azure or other charges, costs, or damages that result from running the demos, the sample files, or the code in this repository. Review current Azure pricing, monitor your usage, and delete resources you no longer need. This project isn't affiliated with or endorsed by Microsoft. Microsoft, Azure, and Microsoft Foundry are trademarks of the Microsoft group of companies.

## Connect

- Blog: [ciraltos.com](https://www.ciraltos.com)
- Course: [My Cloud Coach](https://mycloud.coach)
