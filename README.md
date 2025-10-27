


# 🧠 AI Data Analyst Assistant

A simple **Streamlit-based AI Data Analyst** that uses **OpenAI** or **Google Gemini** models to analyze datasets, clean data, and generate visual insights — all through an interactive chat interface.

---

## 📁 Directory Structure

```

ram89toronto-opencodeinterpreterv1/
├── app.py
├── prompts.py
└── requirements.txt

````

---

## 🚀 Overview

This app helps you explore and analyze data conversationally.
It guides you through three main stages:

1.  **Data Preparation** – Checks if the dataset is tidy or transactional and ensures data integrity.
2.  **Quick Insights** – Generates visual and statistical summaries of your data.
3.  **Advanced Analytics** – Runs regression, clustering, or predictive analysis depending on data type.

---

## 🧩 Files Description

### `app.py`

* The main Streamlit application.
* Provides a chat-based interface with real-time responses.
* Supports **OpenAI GPT-4** and **Google Gemini Pro** models.
* Displays text, code, and visual outputs dynamically.
* Saves uploaded files locally in a `/workspace` directory for analysis.

### `prompts.py`

* Defines the system prompt that instructs the assistant.
* Keeps responses structured, visual, and easy to understand (ELI5 style).
* Follows a step-by-step data analysis workflow.

### `requirements.txt`

Lists all Python dependencies required to run the project.

```python
streamlit
pandas
openai
google-generativeai
scikit-learn
matplotlib
seaborn
plotly
openpyxl
xlrd
open-interpreter


-----

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone [https://github.com/](https://github.com/)<your-username>/ram89toronto-opencodeinterpreterv1.git
cd ram89toronto-opencodeinterpreterv1
```

### 2️⃣ Create and Activate a Virtual Environment

```bash
# Create the environment
python -m venv venv

# Activate on macOS/Linux
source venv/bin/activate     

# Activate on Windows
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Streamlit App

```bash
streamlit run app.py
```

### 🔑 Configuration

1.  Open the sidebar in the app.
2.  Select your AI provider — OpenAI or Gemini.
3.  Enter your API key.
4.  Click **Configure API** to initialize the assistant.

Once configured, you can start chatting and analyzing your dataset instantly.

### 📊 Usage

1.  Upload a CSV or XLSX file.
2.  The assistant identifies the dataset type (tidy or transactional).
3.  It checks for missing values, outliers, and data consistency.
4.  You can request visualizations, summaries, and advanced analytics.

### 🧠 Example Workflow

1.  Launch the app and configure your API key.
2.  Upload a dataset — e.g., `sales_data.csv`.
3.  The AI determines structure, identifies issues, and provides insights.
4.  Continue the conversation to perform deeper analysis or modeling.

-----

## 🛠️ Tech Stack

  * **Frontend:** Streamlit
  * **AI Models:** OpenAI GPT-4, Gemini Pro
  * **Computation Engine:** Open Interpreter
  * **Visualization:** Matplotlib, Seaborn, Plotly
  * **Data Handling:** Pandas, Scikit-learn

-----

## 💡 Future Enhancements

  - [ ] Support for SQL databases
  - [ ] Multi-file analysis
  - [ ] Automated data cleaning workflows
  - [ ] Exportable report generation

-----

## 📜 License

This project is licensed under the **MIT License**.

Feel free to use and modify it for your own projects.

-----

Made with ❤️ by Ram

