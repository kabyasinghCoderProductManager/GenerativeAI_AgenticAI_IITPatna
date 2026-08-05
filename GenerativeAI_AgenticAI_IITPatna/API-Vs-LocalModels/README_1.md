# Study Notes: Trade-Offs at a Glance

## Topic
Comparison between **Paid APIs** and **Local Models** for AI usage.

---

## 1. Main Categories Compared
- **Paid APIs**: OpenAI, Anthropic, Gemini
- **Local Models**: Hugging Face, Ollama, LLaMA, Mistral

---

## 2. Quick Comparison Table

| Factor    | Paid APIs | Local Models |
|---|---|---|
| **Cost** | Pay-per-use (tokens) | Free after setup, but hardware costs apply |
| **Speed** | Usually faster due to optimized servers | Slower unless you have strong hardware |
| **Accuracy** | SOTA models, usually very high | Depends on model quality |
| **Privacy** | Data leaves your environment | Data stays local |
| **Control** | Limited, mostly black-box systems | Full control, can fine-tune or modify |
| **Setup** | Easy, usually just an API key | More effort: downloads, dependencies, configuration |

---

## 3. Key Study Notes

### Paid APIs
**Advantages**
- Fast to start
- High performance
- Often better accuracy
- No need to manage infrastructure

**Disadvantages**
- Ongoing token cost
- Less control over the model
- Privacy concerns because data is sent outside your environment

### Local Models
**Advantages**
- Better privacy because data stays local
- More customization and control
- No per-token usage cost after setup

**Disadvantages**
- Slower without strong hardware
- Setup is more complex
- Accuracy may be lower depending on the model used

---

## 4. When to Choose What

### Choose Paid APIs if:
- You want quick setup
- You need top accuracy
- You prefer speed and ease of use
- You do not want to manage local infrastructure

### Choose Local Models if:
- Privacy is critical
- You need model control or fine-tuning
- You want to avoid recurring API costs
- You have the hardware and technical setup skills

---

## 5. Easy Memory Trick
- **Paid APIs = easy, fast, accurate, but less private and less controllable**
- **Local Models = private and flexible, but harder to set up and may be slower**

---

## 6. One-Line Summary
**Paid APIs are best for convenience and performance, while local models are best for privacy and control.**



# Study Notes: Setting Up Your Environment

## Topic
Basic environment setup for using **APIs**, **Hugging Face**, and **Ollama**.

---

## 1. For APIs
- Install the required SDKs:
  - `openai`
  - `anthropic`
  - `google-generativeai`
- Store API keys securely:
  - use a `.env` file
  - or use a secrets manager

### Key Idea
APIs are easy to start with, but credentials must be handled safely.

---

## 2. For Hugging Face
- Install:
  - `transformers`
  - `huggingface_hub`
- Authenticate using a **Hugging Face token**

### Key Idea
Hugging Face setup usually needs both the libraries and account authentication.

---

## 3. For Ollama
- Download and install **Ollama**
- Supported platforms mentioned:
  - Mac
  - Linux
  - Windows preview
- Pull a model using:

```bash
ollama pull mistral
```

- Query models locally using simple commands

### Key Idea
Ollama is useful for running models locally after installation and model download.

---

## 4. Quick Summary Table

| Platform | What to install | Extra step |
|---|---|---|
| APIs | SDKs like `openai`, `anthropic`, `google-generativeai` | Store API keys securely |
| Hugging Face | `transformers`, `huggingface_hub` | Authenticate with token |
| Ollama | Ollama app/tool | Pull models like `mistral` |

---

## 5. Memory Trick
- **APIs** â†’ install SDKs + protect keys
- **Hugging Face** â†’ install libraries + login token
- **Ollama** â†’ install app + pull model locally

---

## 6. One-Line Summary
**To set up your environment, install the right tools, secure credentials, and authenticate or download models depending on the platform.**