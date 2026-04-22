import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export const MiniOfferModal = ({ onClose }) => {
  const formConfig = courseForms['Mini offer'] || [];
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
    const saved = localStorage.getItem(`response_Preminum offer`);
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
    // Use the API_BASE_URL variable for the endpoint
    const url = `${API_BASE_URL}/module5/mini-offer`;
    const payload = {
      mini_offer_type: formData.mini_offer_type || "",
      mini_offer_title: formData.mini_offer_title || "",
      niche: formData.niche || "",
      key_promise: formData.key_promise || "",
      content_format: formData.content_format || "",
      target_group: formData.target_group || "",
      pain_point: formData.pain_point || "",
      key_elements: formData.key_elements || "",
      unique_value: formData.unique_value || "",
      benefits: formData.benefits || "",
      bonuses: formData.bonuses || "",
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
        localStorage.setItem(`response_Preminum offer`, JSON.stringify(data));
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
      <ChatModal title="Preminum offer" displayTitle="Mini oferta" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} responseRef={responseRef} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
    </>
  );
};