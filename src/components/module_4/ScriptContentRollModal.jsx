import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export const ScriptContentRollModal = ({ onClose }) => {
  const formConfig = courseForms['A series of factual films'] || [];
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
    const saved = localStorage.getItem(`response_A series of factual films`);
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
    // Use the new API endpoint
    const url = `${API_BASE_URL}/module4/content-roll-script`;
    const email = localStorage.getItem('customerEmail');
    const payload = {
      niche: formData.niche || "",
      offer_type: formData.offer_type || "",
      offer_title: formData.offer_title || "",
      offer_promise: formData.offer_promise || "",
      offer_link: formData.offer_link || "",
      audience: formData.audience || "",
      pain_point: formData.pain_point || "",
      goal: formData.goal || "",
      awareness_level: formData.awareness_level || "",
      reel_topic: formData.reel_topic || "",
      reel_tips: formData.reel_tips || "",
      expertise: formData.expertise || "",
      tone: formData.tone || "",
      sales_style: formData.sales_style || "",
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
      if (response?.status === 200) {
        localStorage.setItem(`response_A series of factual films`, JSON.stringify(data));
      }
      setApiResponse(data);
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

  return (
    <>
      <ChatModal title="A series of factual films" displayTitle="Skrypt dla rolki treści" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} responseRef={responseRef} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
    </>
  );
};