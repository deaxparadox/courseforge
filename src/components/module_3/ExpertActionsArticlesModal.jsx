import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export const ExpertActionsArticlesModal = ({ onClose }) => {
  const formConfig = courseForms['3 expert actions'] || [];
  const [formData, setFormData] = useState({});
  const [apiResponse, setApiResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const formRef = useRef(null);

  useEffect(() => {
    const saved = localStorage.getItem(`response_3 expert actions`);
    if (saved) {
      setApiResponse(saved ? JSON.parse(saved) : null);
    }
  }, [])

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
        niche: formData.brandNicheTheme || '',
        target_group: formData.targetGroup || '',
        problems: formData.problemsSolved || '',
        outcomes: formData.effectsAchieved || '',
        email
      };
      const response = await fetch(`${API_BASE_URL}/module3/expert-actions`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(payload)
      });
      const data = await response.json();
      if (response?.status === 200) {
        localStorage.setItem(`response_3 expert actions`, JSON.stringify(data));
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
      <ChatModal title="3 expert actions" displayTitle="3 działania eksperta" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
    </>
  );
};