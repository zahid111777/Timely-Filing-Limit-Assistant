<<<<<<< HEAD
# Timely Filing Limit Assistant

A web-based application that helps users quickly find timely filing limits for insurance claims. The assistant uses AI-powered search and LangChain to provide accurate, up-to-date information about insurance claim deadlines across different states and network types.

## Features

- 🔍 **Real-time Web Search**: Uses Tavily Search API to fetch accurate, current timely filing limit information
- 🤖 **AI-Powered Responses**: Leverages OpenAI's language models to provide intelligent, contextual answers
- 💬 **Streamlit UI**: Clean, responsive web interface for easy interaction
- 🏥 **Insurance Specific**: Supports queries for different insurance companies, states, and network types
- 🔐 **Secure Configuration**: Environment variable management for API keys

## Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/)
- **Backend**: Python with [LangChain](https://www.langchain.com/)
- **AI/LLM**: [OpenAI API](https://openai.com/api/)
- **Search**: [Tavily Search API](https://tavily.com/)

## Requirements

- Python 3.8+
- API Keys:
  - OpenAI API Key
  - Tavily API Key

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd "Timely Filing Limit Assistant"
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   - Create a `keys/.env` file in the project root
   - Add your API keys:
     ```
     OPENAI_API_KEY=your_openai_api_key
     TAVILY_API_KEY=your_tavily_api_key
     ```

## Usage

1. **Start the application**:
   ```bash
   streamlit run frontend/ui.py
   ```

2. **Open your browser**:
   - Navigate to `http://localhost:8501`
   - The Streamlit app will open automatically

3. **Use the assistant**:
   - Enter the insurance company name
   - Select your state
   - Choose the network type
   - Click to retrieve timely filing limit information

## Project Structure

```
Timely Filing Limit Assistant/
├── README.md
├── requirements.txt
├── keys/
│   └── .env (Create this file with your API keys)
├── backend/
│   └── src/
│       ├── main.py (Core backend logic with web search integration)
│       └── __pycache__/
└── frontend/
    └── ui.py (Streamlit web interface)
```

## Configuration

### Environment Variables

The application requires the following environment variables in `keys/.env`:

- `OPENAI_API_KEY`: Your OpenAI API key for LLM access
- `TAVILY_API_KEY`: Your Tavily API key for web search functionality

### Customization

You can modify the following in the code:
- **Search parameters**: Adjust `max_results` and `search_depth` in `backend/src/main.py`
- **UI styling**: Customize CSS in `frontend/ui.py`
- **LLM model**: Change the OpenAI model in the configuration

## API Documentation

### Backend Functions

- `search_web_results(insurance_name, state, network_type)`: Searches the web for timely filing limit information
  - Returns: List of dictionaries with `title`, `url`, and `content`

## Getting API Keys

1. **OpenAI API Key**:
   - Visit [OpenAI Platform](https://platform.openai.com/)
   - Sign up or log in
   - Create a new API key in your account settings

2. **Tavily Search API Key**:
   - Visit [Tavily](https://tavily.com/)
   - Sign up for an account
   - Get your API key from the dashboard

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any bugs or feature requests.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This tool provides information for reference purposes only. Always verify filing deadlines directly with your insurance company or regulatory body, as timely filing limits may vary and update frequently.

## Support

For issues or questions, please open an issue on the GitHub repository.
=======
# Timely-Filing-Limit-Assistant
>>>>>>> 66c3774fffe288ed7fe1852331cb1493d41cf49f
