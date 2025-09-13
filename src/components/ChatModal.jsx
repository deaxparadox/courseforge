import { Toaster } from 'react-hot-toast'
import { MarkdownRendererData } from './TextFormat'
import { useEffect, useState } from 'react';

function ChatModal({ title, onClose, formRef, handleSubmit, formConfig, formData, handleChange, loading, apiResponse, responseRef, handleRegenerate,setApiResponse }) {
    const [showResetConfirm, setShowResetConfirm] = useState(false);
    const [resetLoading, setResetLoading] = useState(false)
    const [message, setMessage] = useState({})
    const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

    useEffect(() => {
        if (message?.sucess) {
            setTimeout(() => {
                setShowResetConfirm(false);
                setMessage({})
            }, 2000)
        }
    }, [message])

    const handleReset = async () => {
        setResetLoading(true);
        setMessage({});
        const url = `${API_BASE_URL}/create-session`;
        const email = localStorage.getItem('customerEmail');
        const payload = {
            email
        };
        try {
            const response = await fetch(url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(payload),
            });
            const data = await response.json();
            console.log(data)
            if (response?.status === 201) {
                setMessage({ sucess: data.message });
                localStorage.removeItem(`response_${title}`)
                setApiResponse(null)
            } else {
                setMessage({ error: "Server Error" })
            }
            setResetLoading(false);

        } catch (error) {
            setMessage({ error: "Server Error" });
            setResetLoading(false);
        }
    };


    return (
        <div className="fixed bottom-20 right-6 z-50 w-[400px] h-[450px] bg-white rounded-xl shadow-2xl flex flex-col border border-gray-200">
            <Toaster position="top-right" />
            <div className="flex items-center w-full  px-4 py-3 border-b border-gray-100 bg-[#5035f6] rounded-t-xl">
                <h2 className="text-[15px] font-bold text-white w-[70%]">{title}</h2>

                <div className='w-[30%] flex items-center justify-end'>
                    <button onClick={() => setShowResetConfirm(true)} className="cursor-pointer text-xs p-2 rounded-lg bg-white text-red-500 shadow-2xl font-bold">
                        Reset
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
                    {formConfig.map(field => (
                        <div key={field.name} className="mb-4">
                            <label className="block text-gray-700 mb-1">{field.label}</label>
                            <input
                                type={field.type}
                                name={field.name}
                                value={formData[field.name] || ''}
                                onChange={handleChange}
                                className="w-full border border-gray-300 rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-[#5035f6]"
                            />
                        </div>
                    ))}
                    {formConfig.length > 0 && (
                        <button type="submit" disabled={loading} className={`w-full bg-[#5035f6] text-white py-2 rounded hover:bg-[#3d28b1] ${loading ? 'cursor-not-allowed' : "cursor-pointer"}`}>{loading ?
                            <div className="flex justify-center items-center">
                                <div className="loader border-4 border-gray-200 border-t-[#5035f6] rounded-full w-6 h-6 animate-spin"></div>
                            </div>
                            : "Submit"}</button>
                    )}
                </form>
                {apiResponse && (
                    <div ref={responseRef} className="mt-4 p-3 bg-gray-100 rounded text-sm text-gray-800 border border-gray-200">
                        {apiResponse.result ? (
                            <>
                                <div className="font-bold mb-2">Result:</div>
                                <MarkdownRendererData content={apiResponse.result}></MarkdownRendererData>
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
                            Regenerate
                        </button>
                    </div>
                )}
            </div>
            {showResetConfirm && (
                <div className="absolute inset-0 bg-black/20 flex rounded-xl justify-center items-center z-50">
                    <div className="bg-white flex flex-col gap-3 rounded-lg shadow-xl p-6 w-96 max-w-[80%]">
                        {message?.sucess ? <p className='text-sm text-green-500 py-3'>{message?.sucess}</p> : resetLoading ?
                            <div className="py-3 flex justify-center items-center">
                                <div className="loader border-4 border-gray-200 border-t-[#5035f6] rounded-full w-8 h-8 animate-spin"></div>
                            </div>
                            :
                            <>
                                <h3 className="text-md font-semibold text-gray-800">End session and create new?</h3>
                                <p className="text-sm text-gray-600">
                                    This will clear your current form and start a new session.
                                </p>
                                {message?.error && <p className='text-red-500 text-sm'>{message?.error}</p>}
                                <div className="flex justify-end space-x-3">
                                    <button
                                        onClick={() => {
                                            setShowResetConfirm(false)
                                            setMessage({})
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
                            </>}
                    </div>
                </div>
            )}

        </div>
    )
}

export default ChatModal
