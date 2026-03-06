# AI Usage Documentation

## AI Tools Used

The following AI tools were used during the completion of this
assignment:

1.  **ChatGPT (OpenAI GPT-5.3)**
    -   Used for guidance on Kubernetes commands, Helm configuration,
        and Kong API Gateway setup.
    -   Assisted in debugging configuration issues and validating
        deployment steps.

------------------------------------------------------------------------

## Purpose of AI Usage

AI was used for the following purposes:

-   Understanding Kubernetes architecture and concepts
-   Troubleshooting CLI errors and configuration issues
-   Validating commands used during deployment

AI was **not used to automatically deploy infrastructure**. 
All commands were executed manually by the user.

------------------------------------------------------------------------

AI assistance helped in the following areas:

### Debugging Issues

AI helped troubleshoot issues such as:

- Kong JWT plugin errors
- Kubernetes ingress routing issues
- Helm deployment conflicts
- KongConsumer and JWT credential configuration
- FastAPI authentication problems

---

## Example Prompt Interactions

## Example Prompt 1

How to configure Kong JWT plugin with KongConsumer in Kubernetes?

Result:

AI provided correct configuration for:

- KongConsumer
- JWT Secret
- KongPlugin

---

## Example Prompt 2


Why am I getting "No mandatory 'iss' in claims" error in Kong JWT plugin?

Result:

AI explained:

Kong JWT plugin requires the **iss claim** to match the consumer key.

Solution:

payload = {
"sub": username,
"iss": "testkey"
}

------------------------------------------------------------------------

## Transparency Statement

This assignment maintains transparency regarding the usage of AI tools.
AI was used strictly as a **learning and documentation assistant**,
while all infrastructure tasks were performed manually.
