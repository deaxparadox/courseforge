import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export const LeadMagnetPageModal = ({ onClose }) => {
  const formConfig = courseForms['Lead Magnet'] || [];
  const [formData, setFormData] = useState({});
  const [apiResponse, setApiResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const responseRef = useRef(null);
  const formRef = useRef(null);

  useEffect(() => {
    const saved = localStorage.getItem(`response_Lead Magnet`);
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
    // Use the API_BASE_URL variable for the endpoint
    const url = `${API_BASE_URL}/module4/lead-magnet-content`;
    const email = localStorage.getItem('customerEmail');
    const payload = {
      lead_magnet_type: formData.lead_magnet_type || "",
      lead_magnet_title: formData.lead_magnet_title || "",
      topic: formData.topic || "",
      promise: formData.promise || "",
      audience: formData.audience || "",
      problem: formData.problem || "",
      goal: formData.goal || "",
      awareness: formData.awareness || "",
      objections: formData.objections || "",
      topics: formData.topics || "",
      unique_approach: formData.unique_approach || "",
      benefits: formData.benefits || "",
      includes_tools: formData.includes_tools || "",
      tone: formData.tone || "",
      header_styles: formData.header_style || "",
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
        localStorage.setItem(`response_Lead Magnet`, JSON.stringify(data));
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
      <ChatModal title="Lead Magnet" displayTitle="Treść na stronę lead magnet" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} responseRef={responseRef} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
    </>
  );
};