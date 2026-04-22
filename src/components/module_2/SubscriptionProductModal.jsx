import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export const SubscriptionProductModal = ({ onClose }) => {
  const formConfig = courseForms['How to create a structure for a subscription website'] || [];
  const [formData, setFormData] = useState({});
  const [apiResponse, setApiResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const responseRef = useRef(null);
  const formRef = useRef(null);

  useEffect(() => {
    // Autofill 'niche' from localStorage if available (from Choosing a Niche or Market Research)
    const selectedNiche = localStorage.getItem('selected_Choosing a Niche') || localStorage.getItem('selected_Market Research') || '';
    if (selectedNiche) {
      setFormData(prev => ({ ...prev, niche: selectedNiche }));
    }
    const saved = localStorage.getItem(`response_How to create a structure for a subscription website`);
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
    try {
      // Map camelCase formData to snake_case for API
      const email = localStorage.getItem('customerEmail');
      const payload = {
        product_title: formData.productTitle || '',
        key_promise: formData.keyPromise || '',
        niche: formData.niche || '',
        main_problem: formData.mainProblem || '',
        audience: formData.audience || '',
        current_skills: formData.currentSkills || '',
        target_skills: formData.targetSkills || '',
        pillar_1: formData.pillar1 || '',
        pillar_2: formData.pillar2 || '',
        pillar_3: formData.pillar3 || '',
        pillar_4: formData.pillar4 || '',
        general_topic: formData.generalTopic || '',
        email
      };
      const response = await fetch(`${API_BASE_URL}/module2/subscription-product-structure`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(payload)
      });
      const data = await response.json();
      if (response?.status === 200) {
        localStorage.setItem(`response_How to create a structure for a subscription website`, JSON.stringify(data));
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
    setTimeout(() => {
      if (formRef.current) {
        formRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }, 100);
  };

  return (
    <>
      <ChatModal title="How to create a structure for a subscription website" displayTitle="Jak stworzyć strukturę pod stronę abonamentową" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} responseRef={responseRef} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
    </>
  );
};