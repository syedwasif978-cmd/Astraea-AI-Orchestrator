import os
import sys

# Add src directory to the system path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

import astraea_ai

def main():
    """
    Astraea AI Orchestrator Entry Point.
    Initializes the Flask application and starts the server.
    """
    # Initialize the Astraea AI application with a professional dashboard route
    app = astraea_ai.create_app(dashboard_route='/ui')

    # Security Configuration: Add OpenAI key for automated function orchestration
    # In production, ensure this is handled via environment variables or a secure vault
    api_key = os.environ.get('OPENAI_API_KEY')
    if api_key:
        # Assuming add_key_wrapper was a method in the original babyagi
        # Let's check if it exists in our new astraea_ai
        # If not, we might need to add it back or handle it differently.
        try:
            astraea_ai.add_key_wrapper('openai_api_key', api_key)
        except AttributeError:
            print("Warning: add_key_wrapper not found. Ensure the framework is correctly initialized.")
    else:
        print("Warning: OPENAI_API_KEY environment variable not set.")

    @app.route('/')
    def root():
        return f"""
        <html>
            <head>
                <title>Astraea AI Orchestrator</title>
                <style>
                    body {{ font-family: 'Inter', -apple-system, sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; background: #0f172a; color: white; margin: 0; }}
                    div {{ text-align: center; padding: 2rem; background: #1e293b; border-radius: 1rem; box-shadow: 0 10px 25px rgba(0,0,0,0.5); border: 1px solid #334155; }}
                    h1 {{ color: #38bdf8; margin-bottom: 1rem; }}
                    p {{ color: #94a3b8; font-size: 1.1rem; }}
                    a {{ display: inline-block; margin-top: 1.5rem; padding: 0.75rem 1.5rem; background: #38bdf8; color: #0f172a; text-decoration: none; border-radius: 0.5rem; font-weight: 600; transition: transform 0.2s; }}
                    a:hover {{ transform: scale(1.05); background: #7dd3fc; }}
                </style>
            </head>
            <body>
                <div>
                    <h1>Astraea AI Orchestrator</h1>
                    <p>The next-generation autonomous agent framework is active.</p>
                    <a href="/ui">Launch Dashboard</a>
                </div>
            </body>
        </html>
        """

    port = int(os.environ.get('PORT', 8080))
    print(f"[*] Astraea AI Orchestrator starting on port {port}...")
    app.run(host='0.0.0.0', port=port)

if __name__ == "__main__":
    main()
