import React, { useState, useRef, useEffect } from 'react';
import { courseForms } from '../../data/courseForms';
import toast, { Toaster } from 'react-hot-toast';
import ChatModal from '../ChatModal';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;


export const SaleVideoScriptModal = ({ onClose }) => {
    const formConfig = courseForms['Sales video – diagram'] || [];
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
        const saved = localStorage.getItem(`response_Types of SaleVideoScript`);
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
        const url = `${API_BASE_URL}/module5/sale-video-script`;
        const email = localStorage.getItem('customerEmail');
        const payload = {
            course_name: formData.course_name,
            main_topic: formData.main_topic,
            target_group: formData.target_group,
            main_problem: formData.main_problem,
            main_promise: formData.main_promise,
            course_price: formData.course_price,
            course_duration: formData.course_duration,
            course_format: formData.course_format,

            host_name: formData.host_name,
            industry_experience: formData.industry_experience,
            key_competencies: formData.key_competencies,
            breakthrough_story: formData.breakthrough_story,
            unique_methodology: formData.unique_methodology,

            clients_number: formData.clients_number,
            customer_results: formData.customer_results,
            best_testimonials: formData.best_testimonials,
            case_study: formData.case_study,
            awards_honors: formData.awards_honors,

            main_modules: formData.main_modules,
            valuable_elements: formData.valuable_elements,
            tools_materials: formData.tools_materials,
            support_description: formData.support_description,

            bonuses_list: formData.bonuses_list,
            bonuses_value: formData.bonuses_value,
            highlight_bonus: formData.highlight_bonus,

            time_limit: formData.time_limit,
            quantity_limit: formData.quantity_limit,
            limit_justification: formData.limit_justification,
            delay_consequences: formData.delay_consequences,

            alternative_solutions_price: formData.alternative_solutions_price,
            cost_of_not_solving: formData.cost_of_not_solving,
            unique_advantages: formData.unique_advantages,

            warranty_type: formData.warranty_type,
            warranty_terms: formData.warranty_terms,
            additional_assurances: formData.additional_assurances,

            recording_tone: formData.recording_tone,
            communication_style: formData.communication_style,
            main_emotions: formData.main_emotions,

            sample_transcripts: formData.sample_transcripts,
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
                localStorage.setItem(`response_Types of SaleVideoScript`, JSON.stringify(data));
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
            <ChatModal title="Skrypt wideo sprzedażowego" onClose={onClose} formRef={formRef} handleSubmit={handleSubmit} formConfig={formConfig} formData={formData} handleChange={handleChange} loading={loading} apiResponse={apiResponse} handleRegenerate={handleRegenerate} setApiResponse={setApiResponse} />
        </>
    );

};
