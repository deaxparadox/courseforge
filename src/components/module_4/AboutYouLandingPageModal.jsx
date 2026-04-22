import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export const AboutYouLandingPageModal = ({ onClose }) => {
  const formConfig = courseForms['Marketing Funnel'] || [];
  const [formData, setFormData] = useState({});
  const [apiResponse, setApiResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const responseRef = useRef(null);
  const formRef = useRef(null);

  useEffect(() => {
    const saved = localStorage.getItem(`response_Marketing Funnel`);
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
    // Use the new API endpoint URL
    const url = `${API_BASE_URL}/module4/about-me`;
    const email = localStorage.getItem('customerEmail');
    const payload = {
      name_surname: formData.name_surname || "",
      specialization: formData.specialization || "",
      target_group: formData.target_group || "",
      help_with: formData.help_with || "",
      years_experience: formData.years_experience || "",
      main_achievements: formData.main_achievements || "",
      education_certifications: formData.education_certifications || "",
      methodology_system: formData.methodology_system || "",
      niche: formData.niche || "",
      clients_number: formData.clients_number || "",
      customer_results: formData.customer_results || "",
      awards_honors: formData.awards_honors || "",
      publications: formData.publications || "",
      speeches_lectures: formData.speeches_lectures || "",
      media_interviews: formData.media_interviews || "",
      cooperation_forms: formData.cooperation_forms || "",
      current_clients: formData.current_clients || "",
      own_projects: formData.own_projects || "",
      motto_philosophy: formData.motto_philosophy || "",
      tone: formData.tone || "",
      perspective: formData.perspective || "",
      length: formData.length || "",
      highlight_items: formData.highlight_items || "",
      mini_offer_type: formData.mini_offer_type || "",
      mini_offer_title: formData.mini_offer_title || "",
      key_promise: formData.key_promise || "",
      content_format: formData.content_format || "",
      pain_point: formData.pain_point || "",
      key_elements: formData.key_elements || "",
      unique_value: formData.unique_value || "",
      benefits: formData.benefits || "",
      bonuses: formData.bonuses || "",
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
        localStorage.setItem(`response_Marketing Funnel`, JSON.stringify(data));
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
      <ChatModal title="Marketing Funnel" displayTitle="Tekst O TOBIE na stronie docelowej" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} responseRef={responseRef} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
    </>

  );
};