import os
from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, APIConnectionError, APITimeoutError, APIStatusError, APIError
from app.prompts.coach import ASCENDRA_SYSTEM_PROMPT, build_coach_prompt



load_dotenv()


api_key = os.getenv("NVIDIA_API_KEY")

if not api_key:
    raise ValueError(
        "NVIDIA_API_KEY not found."
    )


client = OpenAI(
    api_key=api_key,
    base_url="https://integrate.api.nvidia.com/v1"
)


def ask_coach(
    user_information: str,
    memories: str,
    dream: str,
    progress: str,
    relevant_knowledge: str,
    conversation_history: str,
    current_question: str
):
    coach_prompt = build_coach_prompt(
        user_information=user_information,
        memories=memories,
        dream=dream,
        progress=progress,
        relevant_knowledge=relevant_knowledge,
        conversation_history=conversation_history,
        current_question=current_question
    )

    try:
        response = client.chat.completions.create(
            model="nvidia/nemotron-3-ultra-550b-a55b",
            messages=[
                {
                    "role": "system",
                    "content": ASCENDRA_SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": coach_prompt
                }
            ]
        )

        if not response.choices:
            raise ValueError(
                "NVIDIA returned an empty response."
            )

        content = response.choices[0].message.content

        if not content:
            raise ValueError(
                "NVIDIA returned empty content."
            )

        return content

    except AuthenticationError:
        raise RuntimeError(
            "NVIDIA authentication failed. "
            "Check NVIDIA_API_KEY.s"
        )

    except APITimeoutError:
        raise RuntimeError(
            "NVIDIA request timed out."
        )

    except APIConnectionError:
        raise RuntimeError(
            "Unable to connect to NVIDIA."
        )

    except APIStatusError as error:
        raise RuntimeError(
            f"NVIDIA API error: {error.status_code}."
        )

    except APIError:
        raise RuntimeError(
            "NVIDIA API error occurred."
        )