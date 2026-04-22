import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export const ContentMonthAdvanceModal = ({ onClose }) => {
  const formConfig = courseForms['Creating content a month in advance'] || [];
  const [formData, setFormData] = useState({});
  const [apiResponse, setApiResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const formRef = useRef(null);

  useEffect(() => {
    // Autofill 'mainTopicNiche' from localStorage if available (from Choosing a Niche or Market Research)
    const selectedNiche = localStorage.getItem('selected_Choosing a Niche') || localStorage.getItem('selected_Market Research') || '';
    if (selectedNiche) {
      setFormData(prev => ({ ...prev, mainTopicNiche: selectedNiche }));
    }
    const saved = localStorage.getItem(`response_Creating content a month in advance`);
    if (saved) {
      setApiResponse(saved ? JSON.parse(saved) : null);
    }
  }, []);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setApiResponse(null);

    const email = localStorage.getItem('customerEmail');
    try {
      const payload = {
        platform: formData.targetPlatform || '',
        frequency: formData.postingFrequency || '',
        niche: formData.mainTopicNiche || '',
        audience: formData.targetAudience || '',
        formats: formData.formats || '',
        categories: formData.categories || '',
        expertise: formData.expertise || '',
        problems: formData.problems || '',
        tone: formData.tone || '',
        email
      };
      const response = await fetch(`${API_BASE_URL}/module3/creating-content`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(payload)
      });
      const data = await response.json();
      if (response?.status === 200) {
        localStorage.setItem(`response_Creating content a month in advance`, JSON.stringify(data));
      }
      if (!response.ok) {
        setApiResponse({ error: data.error || 'Something went wrong.' });
      } else {
        setApiResponse(data);
      }
    } catch (error) {
      setApiResponse({ error: error.message || 'Network error.' });
    }
    setLoading(false);
  };

  const handleRegenerate = () => {
    setFormData({});
    setApiResponse(null);
    setTimeout(() => {
      if (formRef.current) {
        formRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }, 100);
  };

  return (
    <>
      <ChatModal title="Creating content a month in advance" displayTitle="Tworzenie kontentu na miesiąc wprzód" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
    </>
  );
};