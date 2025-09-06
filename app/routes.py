from flask import Blueprint, render_template, request, jsonify, session
import uuid
from . import ragchain
main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Main chat page."""
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    return render_template('index.html')

@main_bp.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages."""
    
    if not ragchain.is_initialized:
        if not ragchain.initialize_chatbot():
            return jsonify({'error': 'Failed to initialize chatbot. Please check your API key and notes directory.'}), 500
    
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        show_sources = data.get('show_sources', False)
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        if ragchain.rag_chain is None:
            return jsonify({'error': 'RAG chain not initialized'}), 500
        # Get response from RAG chain
        response = ragchain.rag_chain.invoke({"input": user_message})
        
        # Process the response text to convert markdown to HTML
        processed_response = ragchain.process_markdown(response["answer"])
        
        result = {
            'response': processed_response
        }
        
        # Only include sources if requested
        if show_sources:
            result['sources'] = [
                {
                    'content': doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content,
                    'source': doc.metadata.get('source', 'N/A')
                }
                for doc in response.get("context", [])
            ]
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@main_bp.route('/status')
def status():
    """Check if the chatbot is ready."""
    return jsonify({'initialized': ragchain.is_initialized})
