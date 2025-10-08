import React, { useState, useRef, useEffect } from "react";
// import parse from "html-react-parser";
// import DOMPurify from "dompurify";

import { ChatMessage } from "./TextFormat";
import { FiMaximize2, FiMinimize2 } from "react-icons/fi";
import { FiCopy } from "react-icons/fi";

export const Chatbot = ({ onClose, selectedTitle }) => {
  // const params = new URLSearchParams(location.search);
  // const selectedTitle = params.get('title') || '';
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState("");
  const [loading, setLoading] = useState(false);
  const [isTyping, setIsTyping] = useState(false);
  const [showResetConfirm, setShowResetConfirm] = useState(false);
  const [resetLoading, setResetLoading] = useState(false);
  const [message, setMessage] = useState({});
  const [isExpanded, setIsExpanded] = useState(false);

  const listRef = useRef(null);
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  const Baseurl = import.meta.env.VITE_API_BASE_URL;

  useEffect(() => {
    if (message?.sucess) {
      setTimeout(() => {
        setShowResetConfirm(false);
        setMessage({});
      }, 2000);
    }
  }, [message]);

  useEffect(() => {
    const path =
      selectedTitle === "wow-ai" ? "response_wow_ai_chat" : "response_wow_ai";
    const saved = localStorage.getItem(path);
    if (saved) {
      setMessages(saved ? JSON.parse(saved) : null);
    } else {
      setMessages([
        {
          id: "1",
          text: `Opowiedz mi więcej o sobie, a pomogę Ci rozwinąć Twój biznes online..`,
          isUser: false,
          timestamp: new Date(),
        },
      ]);
    }
  }, []);

  useEffect(() => {
    if (messages?.length > 0) {
      const path =
        selectedTitle === "wow-ai" ? "response_wow_ai_chat" : "response_wow_ai";
      localStorage.setItem(path, JSON.stringify(messages));
    }
  }, [messages]);

  const handleReset = async () => {
    setResetLoading(true);
    setMessage({});
    const url = `${Baseurl}/create-session`;
    const email = localStorage.getItem("customerEmail");
    const payload = {
      email,
    };
    try {
      const response = await fetch(url, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(payload),
      });
      const data = await response.json();
      console.log(data);
      if (response?.status === 201) {
        setMessage({ sucess: data.message });
        const path =
          selectedTitle === "wow-ai"
            ? "response_wow_ai_chat"
            : "response_wow_ai";
        localStorage.removeItem(path);
        setMessages([
          {
            id: "1",
            text: `Opowiedz mi więcej o sobie, a pomogę Ci rozwinąć Twój biznes online..`,
            isUser: false,
            timestamp: new Date(),
          },
        ]);
      } else {
        setMessage({ error: "Server Error" });
      }
      setResetLoading(false);
    } catch (error) {
      setMessage({ error: "Server Error" });
      setResetLoading(false);
    }
  };

  // Helper: are we close enough to the bottom that we should auto-scroll?
  const isNearBottom = () => {
    const el = listRef.current;
    if (!el) return true;
    const threshold = 120; // px
    const distanceFromBottom = el.scrollHeight - el.scrollTop - el.clientHeight;
    return distanceFromBottom <= threshold;
  };

  const scrollToBottom = (smooth = true) => {
    const el = messagesEndRef.current;
    if (!el) return;
    el.scrollIntoView({ behavior: smooth ? "smooth" : "auto", block: "end" });
  };

  useEffect(() => {
    requestAnimationFrame(() => scrollToBottom(false));
  }, []);

  // When messages or typing bubble changes, auto-scroll if user is near bottom
  useEffect(() => {
    if (isNearBottom()) {
      requestAnimationFrame(() => scrollToBottom(true));
    }
  }, [messages, isTyping]);
  const simulateTyping = async (text) => {
    await new Promise((resolve) =>
      setTimeout(resolve, 500 + Math.random() * 500)
    );

    const newMessage = {
      id: Date.now().toString(),
      text: "",
      isUser: false,
      timestamp: new Date(),
    };
    setIsTyping(false);

    setMessages((prev) => [...prev, newMessage]);

    for (let i = 0; i < text.length; i++) {
      await new Promise((resolve) => setTimeout(resolve, 10));
      setMessages((prev) =>
        prev.map((msg) =>
          msg.id === newMessage.id ? { ...msg, text: msg.text + text[i] } : msg
        )
      );
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!inputValue.trim() || loading) return;

    const userMessage = {
      id: Date.now().toString(),
      text: inputValue,
      isUser: true,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInputValue("");
    setLoading(true);

    // scroll after user's message is rendered
    requestAnimationFrame(() => scrollToBottom(true));
    setIsTyping(true);

    const email = localStorage.getItem("customerEmail");

    const path = selectedTitle === "wow-ai" ? "/demo/chat" : "/chat";
    try {
      const response = await fetch(Baseurl + path, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: userMessage.text, email }),
      });

      const data = await response.json();

      const botResponse = data.result;

      let text = "";

      text = botResponse
        ? botResponse
        : "Przepraszamy, nie udało mi się wygenerować odpowiedzi. Spróbuj ponownie.";

      await simulateTyping(text);
    } catch (error) {
      await simulateTyping(
        "Przepraszamy, coś poszło nie tak. Spróbuj ponownie."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  const handleCopy = () => {
    if (!messages || messages.length === 0) return;

    const chatText = messages
      .map((msg) => (msg.isUser ? "You: " : "Agent: ") + msg.text)
      .join("\n");
    navigator.clipboard
      .writeText(chatText)
      .then(() => {
        setMessage({ sucess: "Chat copied to clipboard!" });
        setShowResetConfirm(true);
      })
      .catch(() => {
        setMessage({ error: "Failed to copy chat." });
        setShowResetConfirm(true);
      });
  };

  return (
    <div
      className={`fixed bottom-20 right-6 z-50  ${
        isExpanded ? "w-[800px] h-[550px] md:w-[700px] sm:w-[600px] max-[840px]:w-[650px] max-[685px]:w-[480px] max-[560px]:w-[420px] max-[440px]:w-[360px]" : "w-[400px] h-[450px]"
      }   bg-white rounded-xl shadow-2xl flex flex-col border border-gray-200`}
    >
      {/* Header */}
      <div className="flex items-center w-full px-4 py-3 border-b border-gray-100 bg-[#5035f6] rounded-t-xl">
        <h2 className="text-[15px] font-bold text-white w-[70%]">Wow AI</h2>
        {onClose && (
          <div className="w-[30%] flex items-center justify-end">
            <button
              onClick={() => setShowResetConfirm(true)}
              className="cursor-pointer text-xs p-2 rounded-lg bg-white text-red-500 shadow-2xl font-bold ml-1"
            >
              Reset
            </button>
            <button
              onClick={() => setIsExpanded((prev) => !prev)}
              className="text-white text-xl font-bold ml-2 cursor-pointer w-[25px] h-[25px]"
              title={isExpanded ? "Collapse" : "Expand"}
            >
              {isExpanded ? <FiMinimize2 /> : <FiMaximize2 />}
            </button>
            <button
              className="text-white hover:text-gray-200 text-2xl font-bold ml-2 cursor-pointer"
              onClick={onClose}
              title="Close"
            >
              &times;
            </button>
          </div>
        )}
      </div>

      {/* Messages Container */}
      <div
        ref={listRef}
        className="flex-1 p-4 overflow-y-auto space-y-4 scroll-smooth"
      >
        {messages.map((message) => (
          <div
            key={message.id}
            className={`flex ${
              message.isUser ? "justify-end" : "justify-start"
            }`}
          >
            <div
              className={`max-w-[80%] p-3 pb-0 rounded-lg text-sm ${
                message.isUser
                  ? "bg-[#5035f6] text-white rounded-br-none"
                  : "bg-gray-100 text-gray-800 rounded-bl-none"
              }`}
            >
              <ChatMessage content={message.text}></ChatMessage>
            </div>
          </div>
        ))}

        {/* Typing Animation (stays just above the sentinel) */}
        {isTyping && (
          <div className="flex justify-start">
            <div className="bg-gray-100 text-gray-800 p-3 rounded-lg rounded-bl-none max-w-[80%]">
              <div className="flex space-x-1 items-center">
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                <div
                  className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"
                  style={{ animationDelay: "0.1s" }}
                ></div>
                <div
                  className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"
                  style={{ animationDelay: "0.2s" }}
                ></div>
              </div>
            </div>
          </div>
        )}

        {/* Sentinel to scroll to */}
        <div ref={messagesEndRef} />
      </div>

      {/* Input Form */}
      <div className="p-4 border-t border-gray-100">
        <form onSubmit={handleSubmit} className="flex space-x-2 items-center">
          <div className="relative flex-1">
            <button
              type="button"
              onClick={handleCopy}
              className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500 hover:text-[#5035f6] transition-colors cursor-pointer"
              aria-label="Copy chat"
            >
              <FiCopy size={18} />
            </button>
            <input
              ref={inputRef}
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyDown={handleKeyDown}
              onFocus={() => requestAnimationFrame(() => scrollToBottom(true))}
              placeholder="Wpisz wiadomość..."
              disabled={loading || isTyping}
              className="w-full border border-gray-300 rounded-lg pl-10 pr-3 py-2 focus:outline-none focus:ring-2 focus:ring-[#5035f6] disabled:bg-gray-50 disabled:cursor-not-allowed"
            />
          </div>
          <button
            type="submit"
            disabled={loading || isTyping || !inputValue.trim()}
            className="bg-[#5035f6] text-white px-4 py-2 rounded-lg hover:bg-[#3d28b1] disabled:bg-gray-400 disabled:text-gray-100 disabled:cursor-not-allowed transition-colors"
          >
            {loading ? (
              <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
            ) : (
              "Wysłać"
            )}
          </button>
        </form>
      </div>
      {showResetConfirm && (
        <div className="absolute inset-0 bg-black/20 flex rounded-xl justify-center items-center z-50">
          <div className="bg-white flex flex-col gap-3 rounded-lg shadow-xl p-6 w-96 max-w-[80%]">
            {message?.sucess ? (
              <p className="text-sm text-green-500 py-3">{message?.sucess}</p>
            ) : resetLoading ? (
              <div className="py-3 flex justify-center items-center">
                <div className="loader border-4 border-gray-200 border-t-[#5035f6] rounded-full w-8 h-8 animate-spin"></div>
              </div>
            ) : (
              <>
                <h3 className="text-md font-semibold text-gray-800">
                  Zakończyć sesję i utworzyć nową?
                </h3>
                <p className="text-sm text-gray-600">
                  Spowoduje to wyczyszczenie bieżącego formularza i rozpoczęcie
                  nowej sesji.
                </p>
                {message?.error && (
                  <p className="text-red-500 text-sm">{message?.error}</p>
                )}
                <div className="flex justify-end space-x-3">
                  <button
                    onClick={() => {
                      setShowResetConfirm(false);
                      setMessage({});
                    }}
                    className="px-4 py-2 cursor-pointer text-sm rounded border border-gray-300 hover:bg-gray-100"
                  >
                    No
                  </button>
                  <button
                    onClick={handleReset}
                    disabled={resetLoading}
                    className="px-4 py-2 cursor-pointer text-sm rounded bg-[#5035f6] text-white hover:bg-[#4328f3]"
                  >
                    Yes
                  </button>
                </div>
              </>
            )}
          </div>
        </div>
      )}
    </div>
  );
};

export default Chatbot;
