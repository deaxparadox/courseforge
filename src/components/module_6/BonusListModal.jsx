import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;


export const BonusListModal = ({ onClose }) => {
    const formConfig = courseForms['How to create bonuses'] || [];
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
        const saved = localStorage.getItem(`response_Types of Bonus List`);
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
        const url = `${API_BASE_URL}/module5/bonus-list`;
        const email = localStorage.getItem('customerEmail');
        const payload = {
            course_name:formData.course_name,
            main_topic: formData.main_topic,
            target_group:formData.target_group,
            starting_point:formData.starting_point,
            main_objective:formData.main_objective,
            main_challenges:formData.main_challenges,
            main_modules: formData.main_modules,
            key_skills:formData.key_skills,
            related_topics:formData.related_topics,
            next_steps:formData.next_steps,
            additional_skills:formData.additional_skills,
            other_problems:formData.other_problems,
            preferred_formats:formData.preferred_formats,
            email
        };
        console.log(payload,"payload===============")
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
                localStorage.setItem(`response_Types of Bonus List`, JSON.stringify(data));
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
            <ChatModal title="How to create bonuses" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
        </>
    );

};
