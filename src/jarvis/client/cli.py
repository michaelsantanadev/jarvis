
import httpx

API_URL = "http://127.0.0.1:8000/chat"


def send_message(prompt: str) -> str:
    with httpx.Client(timeout=90.0) as client:
        response = client.post(
            API_URL,
            json={"prompt": prompt},
        )

        response.raise_for_status()

        return response.json()["response"]


def main():
    print("JARVIS v0.1.0")
    print("Type 'exit' to close the assistant.\n")

    while True:
        try:
            prompt = input("You: ").strip()

            if prompt.lower() == "exit":
                print("JARVIS: Goodbye!")
                break

            if not prompt:
                continue

            response = send_message(prompt)
            print(f"JARVIS: {response}\n")

        except httpx.RequestError:
            print("JARVIS: Unable to connect to the server.")

        except httpx.HTTPStatusError as error:
            print(f"JARVIS: Server error {error.response.status_code}.")

        except (KeyboardInterrupt, EOFError):
            print("\nJARVIS: Goodbye!")
            break


if __name__ == "__main__":
    main()
