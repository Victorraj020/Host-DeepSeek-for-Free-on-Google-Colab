# Host DeepSeek for Free on Google Colab

This repository contains a Jupyter Notebook that allows you to run DeepSeek on Google's free T4 GPU servers and expose it via a public API using Ngrok.

## Prerequisites

1.  **Google Account**: Required to use Google Colab.
2.  **Ngrok Account**: Required to tunnel the local server to a public URL. Sign up for free at [dashboard.ngrok.com](https://dashboard.ngrok.com).

## Setup Instructions

### Step 1: Get your Ngrok Token
1.  Log in to [dashboard.ngrok.com](https://dashboard.ngrok.com).
2.  Go to **Your Authtoken** on the left sidebar.
3.  Copy your token.

### Step 2: Open the Notebook in Colab
1.  Upload the `deepseek_colab.ipynb` file to your Google Drive or open it directly in Colab.
2.  **Important**: Ensure you are using a GPU Runtime.
    *   Go to **Runtime** -> **Change runtime type**.
    *   Under **Hardware accelerator**, select **T4 GPU**.
    *   Click **Save**.

### Step 3: Run the Code
1.  In the notebook, find the cell with the following line:
    ```python
    ngrok_token = "YOUR_TOKEN_HERE"
    ```
2.  Replace `"YOUR_TOKEN_HERE"` with the token you copied in Step 1.
3.  Run the cells in order.
4.  Wait for the installation and download to complete.
5.  Look for the output: `🚀 YOUR FAST API URL IS: https://....ngrok-free.app 🚀`

## Usage

Once the server is running and you have your public URL, you can send requests to it.

**Example (Python):**

```python
import requests

url = "https://YOUR-LINK.ngrok-free.app/generate"
data = {"prompt": "Write a python function to add two numbers"}
response = requests.post(url, json=data)
print(response.json()['response'])
```

**Note:** This setup uses the `deepseek-coder:1.3b` model for faster inference. You can change the model in the notebook if needed.
