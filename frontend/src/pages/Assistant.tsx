import React, { useState } from 'react';
import axios from 'axios';
import { Send, MessageCircle, BookOpen, AlertCircle } from 'lucide-react';

interface AssistantResponse {
  query: string;
  response: string;
  books: any[];
  has_results: boolean;
}

const Assistant: React.FC = () => {
  const [query, setQuery] = useState('');
  const [conversation, setConversation] = useState<{ role: 'user' | 'assistant'; content: string }[]>([]);
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!query.trim()) return;

    const userMessage = query.trim();

    // Add user message to conversation
    setConversation(prev => [...prev, { role: 'user', content: userMessage }]);
    setQuery('');
    setLoading(true);

    try {
      const response = await axios.get<AssistantResponse>('/api/assistant/query', {
        params: { q: userMessage }
      });

      setConversation(prev => [...prev, {
        role: 'assistant',
        content: response.data.response
      }]);
    } catch (error) {
      console.error('Error getting assistant response:', error);
      setConversation(prev => [...prev, {
        role: 'assistant',
        content: "I'm sorry, I encountered an error. Please try asking about books in our catalogue."
      }]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      handleSend();
    }
  };

  const suggestedQuestions = [
    "What books are available for learning Python?",
    "I'm a beginner in programming. Which books should I read first?",
    "Show me books about machine learning.",
    "Where can I find data science books?",
    "What's available in Artificial Intelligence?"
  ];

  return (
    <div className="min-h-screen bg-ivory text-ink">
      <div className="max-w-4xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-heading text-navy mb-8">AI Library Assistant</h1>

        {/* Conversation Area */}
        <div className="bg-ivory rounded-xl border border-champagne/20 p-6 mb-6 shadow-luxury">
          <div className="flex-1 overflow-y-auto mb-4">
            {conversation.length === 0 ? (
              <div className="text-center py-8">
                <MessageCircle className="w-12 h-12 mx-auto text-champagne/30 mb-4" />
                <h3 className="font-heading text-lg text-navy mb-2">Hello! I'm your AI Library Assistant.</h3>
                <p className="text-dusty mb-4">Ask me about books in our catalogue.</p>

                <div className="grid gap-2 mb-6">
                  {suggestedQuestions.map((q, i) => (
                    <button
                      key={i}
                      onClick={() => {
                        setQuery(q);
                        const el = document.querySelector('[contenteditable="true"]') as HTMLElement;
                        if (el) el.focus();
                      }}
                      className="text-left px-4 py-2 bg-champagne/5 rounded-lg text-sm text-navy hover:bg-champagne/10 transition"
                    >
                      {q}
                    </button>
                  ))}
                </div>

                <p className="text-xs text-dusty/70">
                  I search our actual book catalogue and provide grounded answers. No invented books or fake locations.
                </p>
              </div>
            ) : (
              <div className="space-y-4">
                {conversation.map((msg, i) => (
                  <div key={i} className={msg.role === 'user' ? 'flex justify-end' : ''}>
                    <div
                      className={`max-w-[80%] px-4 py-3 rounded-xl ${
                        msg.role === 'user'
                          ? 'bg-navy text-ivory rounded-br-none'
                          : 'bg-champagne/10 text-navy rounded-bl-none'
                      }`}
                    >
                      <p className="whitespace-pre-line">{msg.content}</p>
                    </div>
                  </div>
                ))}
                {loading && (
                  <div className="bg-champagne/10 p-3 rounded-xl rounded-bl-none">
                    <div className="flex space-x-1">
                      {[...Array(3)].map((_, i) => (
                        <div key={i} className="w-2 h-2 bg-dusty/50 rounded-full animate-bounce" />
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>

          {/* Input Area */}
          <form onSubmit={(e) => { e.preventDefault(); if (query.trim() && !loading) handleSend(); }} className="flex gap-3">
            <textarea
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask about books in our library..."
              className="flex-1 px-4 py-3 rounded-xl border border-champagne/30 focus:outline-none focus:ring-2 focus:ring-champagne/50 bg-ivory resize-none"
              rows={2}
              disabled={loading}
            />
            <button
              type="submit"
              disabled={loading || !query.trim()}
              className="px-6 py-3 bg-navy text-ivory rounded-xl font-medium hover:opacity-90 transition disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
            >
              <Send className="w-4 h-4" />
              <span>Send</span>
            </button>
          </form>
        </div>

        <p className="text-xs text-dusty/70 text-center">
          I only use information from our catalogue. If no books match your query, I'll let you know clearly.
        </p>

        {/* Sample records badge */}
        <footer className="py-4 text-center text-sm text-dusty/70">
          <span className="px-2 py-1 bg-champagne/10 rounded-full text-xs">Sample record</span>
        </footer>
      </div>
    </div>
  );
};

export default Assistant;