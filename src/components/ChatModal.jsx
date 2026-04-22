import { Toaster } from "react-hot-toast";
import { MarkdownRendererData } from "./TextFormat";
import { useEffect, useState } from "react";
import { FiMaximize2, FiMinimize2 } from "react-icons/fi";

function ChatModal({
  title,
  displayTitle,
  onClose,
  formRef,
  handleSubmit,
  formConfig,
  formData,
  handleChange,
  loading,
  apiResponse,
  responseRef,
  handleRegenerate,
  setApiResponse,
}) {
  const [showResetConfirm, setShowResetConfirm] = useState(false);
  const [resetLoading, setResetLoading] = useState(false);
  const [message, setMessage] = useState({});
  const [isExpanded, setIsExpanded] = useState(false);
  const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

  useEffect(() => {
    if (message?.sucess) {
      setTimeout(() => {
        setShowResetConfirm(false);
        setMessage({});
      }, 2000);
    }
  }, [message]);

  const handleReset = async () => {
    setResetLoading(true);
    setMessage({});
    const url = `${API_BASE_URL}/create-session`;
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
        setMessage({ sucess:
         "Odpowiedź skopiowana" });
        localStorage.removeItem(`response_${title}`);
        setApiResponse(null);
      } else {
        setMessage({ error: "Server Error" });
      }
      setResetLoading(false);
    } catch (error) {
      setMessage({ error: "Server Error" });
      setResetLoading(false);
    }
  };

  const handleCopy = () => {
  if (!apiResponse || !apiResponse.result) {
    setMessage({ error: "No response available to copy." });
    setShowResetConfirm(true);
    return;
  }

  const cleanText = apiResponse.result
    .replace(/(\*\*|__)(.*?)\1/g, '$2')
    .replace(/(\*|_)(.*?)\1/g, '$2')    
    .replace(/`{1,3}(.*?)`{1,3}/g, '$1') 
    .replace(/^\s*>\s?/gm, '')          
    .replace(/^-{3,}/gm, '')           
    .replace(/^#+\s?(.*)/gm, '$1')      
    .replace(/!\[.*?\]\(.*?\)/g, '')
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '$1')
    .replace(/^\s*[-*+]\s+/gm, '')
    .trim();

  navigator.clipboard.writeText(cleanText)
    .then(() => {
      setMessage({ sucess: "Response copied to clipboard!" });
      setShowResetConfirm(true);
    })
    .catch(() => {
      setMessage({ error: "Failed to copy response." });
      setShowResetConfirm(true);
    });
};



  return (
        <div
        className={`fixed bottom-20 right-6 z-50 ${
            isExpanded ? "w-[800px] h-[550px] md:w-[700px] sm:w-[600px] max-[840px]:w-[650px] max-[685px]:w-[480px] max-[560px]:w-[420px] max-[440px]:w-[360px]" : "w-[400px] h-[450px]"
        } bg-white rounded-xl shadow-2xl flex flex-col border border-gray-200`}
        >
      <Toaster position="top-right" />
      <div className="flex items-center w-full  px-4 py-3 border-b border-gray-100 bg-[#5035f6] rounded-t-xl">
        <h2 className="text-[15px] font-bold text-white w-[70%]">{displayTitle ?? title}</h2>

        <div className="w-[30%] flex items-center justify-end">
          <button
             onClick={handleCopy} 
            className="cursor-pointer text-xs p-2 rounded-lg bg-white text-red-500 shadow-2xl font-bold"
          >
            Skopiuj
          </button>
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
      </div>
      <div className="flex-1 p-4 overflow-y-auto">
        <form ref={formRef} onSubmit={handleSubmit}>
          {formConfig.map((field) => (
            <div key={field.name} className="mb-4">
              <label className="block text-gray-700 mb-1">{field.label}</label>
              <input
                type={field.type}
                name={field.name}
                value={formData[field.name] || ""}
                onChange={handleChange}
                className="w-full border border-gray-300 rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-[#5035f6]"
              />
            </div>
          ))}
          {formConfig.length > 0 && (
            <button
              type="submit"
              disabled={loading}
              className={`w-full bg-[#5035f6] text-white py-2 rounded hover:bg-[#3d28b1] ${
                loading ? "cursor-not-allowed" : "cursor-pointer"
              }`}
            >
              {loading ? (
                <div className="flex justify-center items-center">
                  <div className="loader border-4 border-gray-200 border-t-[#5035f6] rounded-full w-6 h-6 animate-spin"></div>
                </div>
              ) : (
                "Składać"
              )}
            </button>
          )}
        </form>
        {apiResponse && (
          <div
            ref={responseRef}
            className="mt-4 p-3 bg-gray-100 rounded text-sm text-gray-800 border border-gray-200"
          >
            {apiResponse.result ? (
              <>
                <div className="font-bold mb-2">Wynik:</div>
                <MarkdownRendererData
                  content={apiResponse.result}
                ></MarkdownRendererData>
              </>
            ) : apiResponse.error ? (
              <div className="text-red-600">{apiResponse.error}</div>
            ) : apiResponse.info ? (
              <div>{apiResponse.info}</div>
            ) : null}
            <button
              className="w-full bg-[#5035f6] text-white py-2 rounded hover:bg-[#3d28b1] cursor-pointer mt-4"
              onClick={handleRegenerate}
            >
              
            Zregenerować
            </button>
          </div>
        )}
      </div>
      {showResetConfirm && (
        <div className="absolute inset-0 bg-black/20 flex rounded-xl justify-center items-center z-50">
          <div className="bg-white flex flex-col gap-3 rounded-lg shadow-xl p-6 w-96 max-w-[80%] text-center">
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
                  Spowoduje to wyczyszczenie bieżącego formularza i rozpoczęcie nowej sesji.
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
}

export default ChatModal;
