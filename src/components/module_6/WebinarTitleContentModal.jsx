import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;


export const WebinarTitleContentModal = ({ onClose }) => {
    const formConfig = courseForms['Sales webinar – content'] || [];
    const [formData, setFormData] = useState({});
    const [apiResponse, setApiResponse] = useState(null);
    const [loading, setLoading] = useState(false);
    const responseRef = useRef(null);
    const formRef = useRef(null);

    useEffect(() => {
        const selectedNiche = localStorage.getItem('selected_Choosing a Niche') || localStorage.getItem('selected_Market Research') || '';
        if (selectedNiche) {
            setFormData(prev => ({ ...prev, niche: selectedNiche }));
        }
        const saved = localStorage.getItem(`response_Types of WebinarTitleContent`);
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
        const url = `${API_BASE_URL}
/module5/webinar`;
        const email = localStorage.getItem('customerEmail');
        const payload = {
            course_name: formData.course_name,
            main_topics: formData.main_topics,
            main_promise: formData.main_promise,
            course_price: formData.course_price,

            target_group: formData.target_group,
            main_problems: formData.main_problems,
            main_desires: formData.main_desires,
            awareness_level: formData.awareness_level,

            limiting_beliefs: formData.limiting_beliefs,
            global_opportunities: formData.global_opportunities,
            systems_technologies: formData.systems_technologies,

            title_type: formData.title_type,
            keywords: formData.keywords,
            tone: formData.tone,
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
                localStorage.setItem(`response_Types of WebinarTitleContent`, JSON.stringify(data));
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
            <ChatModal title="Sales webinar – content" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
        </>
    );

};
