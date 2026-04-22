import React, { useState, useEffect, useRef } from 'react';
import { courseForms } from '../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import { ExpertActionsArticlesModal } from './module_3/ExpertActionsArticlesModal';
import Chatbot from './Chat';
import { MarkdownRendererInitailData } from './TextFormat';
import { FiMaximize2, FiMinimize2 } from "react-icons/fi";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

const polishTitles = {
  'Choosing a Niche': 'Wybór niszy',
  'Market Research': 'Badanie rynku',
  'Target Group': 'Grupa docelowa',
  'The Topic of the Course and the Problem you are solving': 'Temat kursu a problem który rozwiązujesz',
  '4 Ways to Generate an Online Course Idea': '4 sposoby generowania pomysłu na kurs online',
};

export const ContentModal = ({ heading, onClose, onNicheComplete }) => {
  const isDefault = heading === 'Assistant';
  const formConfig = courseForms[heading] || [];
  const [formData, setFormData] = useState({});
  const [apiResponse, setApiResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const responseRef = useRef(null);
  const formRef = useRef(null);
  const [selectedPoint, setSelectedPoint] = useState('');
   const [isExpanded, setIsExpanded] = useState(false);

  const [showResetConfirm, setShowResetConfirm] = useState(false);
  const [resetLoading, setResetLoading] = useState(false)
  const [message, setMessage] = useState({})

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
        localStorage.removeItem(`response_${heading}`)
        localStorage.removeItem(`selected_${heading}`)
        setApiResponse(null)
        setSelectedPoint("");
      } else {
        setMessage({ error: "Server Error" })
      }
      setResetLoading(false);

    } catch (error) {
      setMessage({ error: "Server Error" });
      setResetLoading(false);
    }
  };


  useEffect(() => {
    setFormData({});
    const saved = localStorage.getItem(`response_${heading}`);
    setApiResponse(saved ? JSON.parse(saved) : null);
    const selected = localStorage.getItem(`selected_${heading}`);
    setSelectedPoint(selected || '');
  }, [heading]);

  useEffect(() => {
    const autofillMap = {
      'Market Research': ['niche'],
      'Target Group': ['niche'],
      'The Topic of the Course and the Problem you are solving': ['niche'],
    };
    if (autofillMap[heading]) {
      const selectedNiche = localStorage.getItem('selected_Choosing a Niche') || localStorage.getItem('selected_Market Research') || '';
      if (selectedNiche) {
        const newFormData = { ...formData };
        autofillMap[heading].forEach(fieldName => {
          newFormData[fieldName] = selectedNiche;
        });
        setFormData(newFormData);
      }
    } else if (selectedPoint && autofillMap[heading]) {
      const newFormData = { ...formData };
      autofillMap[heading].forEach(fieldName => {
        newFormData[fieldName] = selectedPoint;
      });
      setFormData(newFormData);
    }
  }, [heading]);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setApiResponse(null);

    const email = localStorage.getItem('customerEmail');
    let url = '';
    let payload = {};
    if (heading === 'Choosing a Niche') {
      url = `${API_BASE_URL}/module1/choosing-niche`;
      payload = {
        target_group: formData.targetGroup,
        problem: formData.problem,
        benefit: formData.benefit,
        email
      };
    } else if (heading === 'Market Research') {
      url = `${API_BASE_URL}/module1/market-research`;
      payload = {
        niche: formData.niche,
        email
      };
    } else if (heading === 'The Topic of the Course and the Problem you are solving') {
      url = `${API_BASE_URL}/module1/course-topic`;
      payload = {
        niche: formData.niche,
        email
      };
    } else if (heading === '4 Ways to Generate an Online Course Idea') {
      url = `${API_BASE_URL}/module1/generate-course`;
      payload = {
        profession: formData.profession,
        passions: formData.passions,
        transformation: formData.personalTransformation,
        trends: formData.trends,
        email
      };
    } else if (heading === 'Target Group') {
      url = `${API_BASE_URL}/module1/target-group`;
      payload = {
        niche: formData.niche,
        email
      };
    } else {
      setApiResponse({ info: 'API integration for this form is not implemented yet.' });
      setLoading(false);
      return;
    }
    try {
      const response = await fetch(url, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      });
      const data = await response.json();
      setApiResponse(data);
      if (response?.status === 200) {
        localStorage.setItem(`response_${heading}`, JSON.stringify(data));
      }
      if (heading === 'Choosing a Niche' && onNicheComplete) {
        onNicheComplete();
      }
      setLoading(false);
      setTimeout(() => {
        if (responseRef.current) {
          responseRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      }, 100);
    } catch (error) {
      setApiResponse({ error: 'API call failed' });
      setLoading(false);
    }
  };

  const handleRegenerate = () => {
    setFormData({});
    setTimeout(() => {
      if (formRef.current) {
        formRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }, 100);
  };

  // Double click handler for response points
  const handlePointDoubleClick = (point) => {
    setSelectedPoint(point);
    localStorage.setItem(`selected_${heading}`, point);
    if (navigator && navigator.clipboard) {
      navigator.clipboard.writeText(point);
      toast.success('Copied and saved your selection for future reference!');
    } else {
      toast.success('Copied and saved your selection for future reference!');
    }
  };

  if (heading === '3 expert actions') {
    return <ExpertActionsArticlesModal onClose={onClose} />;
  }

  if (formConfig.length == 0) {
    return <Chatbot onClose={onClose} selectedTitle={heading}></Chatbot>
  }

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
    <div className={`fixed bottom-20 right-6 z-50 ${isExpanded ? "w-[800px] h-[550px] md:w-[700px] sm:w-[600px] max-[840px]:w-[650px] max-[685px]:w-[480px] max-[560px]:w-[420px] max-[440px]:w-[360px]" : "w-[400px] h-[450px]"} bg-white rounded-xl shadow-2xl flex flex-col border border-gray-200`}>
      <Toaster position="top-right" />
      <div className="flex items-center w-full px-4 py-3 border-b border-gray-100 bg-[#5035f6] rounded-t-xl">
        <h2 className="text-[15px] w-[70%] font-bold text-white">{polishTitles[heading] ?? heading}</h2>
        <div className='w-[30%] flex items-center justify-end'>
          <button  onClick={handleCopy}  className="cursor-pointer text-xs p-2 rounded-lg bg-white text-red-500 shadow-2xl font-bold">
            Skopiuj
          </button>
          <button onClick={() => setShowResetConfirm(true)} className="cursor-pointer text-xs p-2 rounded-lg bg-white text-red-500 shadow-2xl font-bold ml-1">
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
              : "Składać"}</button>
          )}
        </form>
        {apiResponse && (
          <div ref={responseRef} className="mt-4 p-3 bg-gray-100 rounded text-sm text-gray-800 border border-gray-200">
            {apiResponse.result ? (
              <>
                <div className="font-bold mb-2">Wynik:</div>
                {heading === 'Choosing a Niche' && (
                  <div className="mb-2 text-xs text-gray-500 italic">Double-click on a niche below to copy it and save for future reference.</div>
                )}
                {(heading === 'Market Research' || heading === 'Target Group' || heading === 'The Topic of the Course and the Problem you are solving' || heading === '4 Ways to Generate an Online Course Idea') && (
                  <div className="mb-2 text-xs text-gray-500 italic">Please save your result for future reference.</div>
                )}
                <MarkdownRendererInitailData
                  content={apiResponse.result}
                  heading={heading}
                  handlePointDoubleClick={handlePointDoubleClick}
                />
                {selectedPoint && (
                  <div className="mt-4 p-2 bg-green-100 border border-green-300 rounded text-green-800 text-sm">
                    <b>Selected:</b> {selectedPoint}
                  </div>
                )}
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
          <div className="bg-white flex flex-col gap-3 rounded-lg shadow-xl p-6 w-96 max-w-[80%]">
            {message?.sucess ? <p className='text-sm text-green-500 py-3'>{message?.sucess}</p> : resetLoading ?
              <div className="py-3 flex justify-center items-center">
                <div className="loader border-4 border-gray-200 border-t-[#5035f6] rounded-full w-8 h-8 animate-spin"></div>
              </div>
              :
              <>
                <h3 className="text-md font-semibold text-gray-800">
                 Zakończyć sesję i utworzyć nową?</h3>
                <p className="text-sm text-gray-600">
                  Spowoduje to wyczyszczenie bieżącego formularza i rozpoczęcie nowej sesji.
                </p>
                {message?.error && <p className='text-red-500 text-sm'>{message?.error}</p>}
                <div className="flex justify-end space-x-3">
                  <button
                    onClick={() => setShowResetConfirm(false)}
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
  );
};
