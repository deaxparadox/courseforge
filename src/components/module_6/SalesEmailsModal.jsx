import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;


export const  SalesEmailsModal = ({ onClose }) => {
    const formConfig = courseForms['Elements of a webinar campaign'] || [];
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
        const saved = localStorage.getItem(`response_Types of SalesEmails`);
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
        const url = `${API_BASE_URL}/module5/sales-emails`;
        const email = localStorage.getItem('customerEmail');
        const payload = {
            target_group: formData.target_group,
            product_name: formData.product_name,
            transformation: formData.transformation,
            usp: formData.usp,
            brand_value_proposition: formData.brand_value_proposition,
            speech_style: formData.speech_style,

            core_product_promise: formData.core_product_promise,
            product_price: formData.product_price,
            main_benefits: formData.main_benefits,
            key_features: formData.key_features,
            best_testimonials: formData.best_testimonials,

            warranty: formData.warranty,
            urgency_elements: formData.urgency_elements,

            communication_examples: formData.communication_examples,

            email_type: formData.email_type,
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
                localStorage.setItem(`response_Types of SalesEmails`, JSON.stringify(data));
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
            <ChatModal title="Elements of a webinar campaign" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
        </>
    );

};
