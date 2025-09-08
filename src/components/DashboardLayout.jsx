import React, { useState, useEffect } from 'react';
import { Navbar } from './Navbar';
import { Sidebar } from './Sidebar';
import { ContentArea } from './ContentArea';
import { useLocation } from 'react-router-dom';
import { ContentModal } from './ContentModal';
import { LiveProductIdeasModal } from './module_2/LiveProductIdeasModal';
import { EvergreenModal } from './module_2/EvergreenModal';
import { ProductLadderModal } from './module_2/ProductLadderModal';
import { CourseStructureModal } from './module_2/CourseStructureModal';
import { SubscriptionProductModal } from './module_2/SubscriptionProductModal';
import { PackagingProcessModal } from './module_2/PackagingProcessModal';
import { ExpertAvatarLifeStoryModal } from './module_3/ExpertAvatarLifeStoryModal';
import { ExpertActivitiesModal } from './module_3/ExpertActivitiesModal';
import { ContentMonthAdvanceModal } from './module_3/ContentMonthAdvanceModal';
import { ContentRollsModal } from './module_4/ContentRollsModal';
import { ScriptContentRollModal } from './module_4/ScriptContentRollModal';
import { LeadMagnetPageModal } from './module_4/LeadMagnetPageModal';
import { AboutYouLandingPageModal } from './module_4/AboutYouLandingPageModal';
import { MiniOfferModal } from './module_4/MiniOfferModal';
import Chat from './Chat';

const DashboardLayout = () => {
  const location = useLocation();
  const params = new URLSearchParams(location.search);
  // Remove local selectedTitle, use state for external value
  const [selectedTitle, setSelectedTitle] = useState('');
  // const selectedTitle = params.get('title') || '';
  const lastParam = location.pathname.split("/").filter(Boolean).pop();
  const [modalOpen, setModalOpen] = useState(false);
  // Track if Choosing a Niche is completed
  const [nicheCompleted, setNicheCompleted] = useState(!!localStorage.getItem('response_Choosing a Niche'));

  
  //Listen for postMessage from parent (WordPress)
  useEffect(() => {
    function handleMessage(event) {
      if (event.data && event.data.type === 'sidebarSelect') {
        console.log('Received postMessage event:', event.data);
        setSelectedTitle(event.data.value || '');
        // setModalOpen(true);
      }
    }
    window.addEventListener('message', handleMessage);
    return () => window.removeEventListener('message', handleMessage);
  }, []);

  // // Auto-open modal when selectedTitle changes (for URL-based navigation)
  useEffect(() => {
    console.log('selectedTitle updated:', selectedTitle);
      setModalOpen(false); 
  }, [selectedTitle]);

  // // NEW: Check for initial state on app load
  useEffect(() => {
    // Check if we're in an iframe
    if (window.parent !== window) {
      // We're in an iframe, try to get initial state from parent
      console.log('App loaded in iframe, requesting initial state...');
      
      // Request initial state from parent
      window.parent.postMessage({ type: 'requestInitialState' }, '*');
      
      // Also try to extract from URL if available
      const urlParams = new URLSearchParams(window.location.search);
      const urlTitle = urlParams.get('title');
      if (urlTitle) {
        console.log('Found title in URL:', urlTitle);
        setSelectedTitle(urlTitle);
        setModalOpen(true);
      }
    }
  }, []);

  // Keep in sync with localStorage (in case of manual clear, etc.)
  useEffect(() => {
    const handler = () => setNicheCompleted(!!localStorage.getItem('response_Choosing a Niche'));
    window.addEventListener('storage', handler);
    return () => window.removeEventListener('storage', handler);
  }, []);

  
  useEffect(()=>{

    if(modalOpen){
       document.getElementById('my-custom-iframe-container').style.width='150px';
        document.getElementById('my-custom-iframe-container').style.height='150px';
    }else{
        document.getElementById('my-custom-iframe-container').style.width='500px';
        document.getElementById('my-custom-iframe-container').style.height='600px';
    }

  },[modalOpen])
  return (
    <div className='flex flex-col h-screen'>
      {/* <Navbar /> */}
      <div className='flex flex-1'>
        {/* <Sidebar nicheCompleted={nicheCompleted} /> */}
        <div className='flex-1'>
          {/* <ContentArea selectedTitle={selectedTitle} /> */}
        </div>
      </div>
      {modalOpen && (
        <div className="fixed bottom-20 right-6 z-1 " id="chat-interface">
          {selectedTitle==='wow-courses-formula-3'?(<Chat onClose={()=>setModalOpen(false)}></Chat>)
          :selectedTitle === 'Live Product iDEAS' ? (
            <LiveProductIdeasModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Evergreen' ? (
            <EvergreenModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Product Ladder' ? (
            <ProductLadderModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Course Structure' ? (
            <CourseStructureModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Subscription Product' ? (
            <SubscriptionProductModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Packaging Process' ? (
            <PackagingProcessModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Expert Avatar - Life Story' ? (
            <ExpertAvatarLifeStoryModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === '3 expert activities - articles, offline appearances, interviews' ? (
            <ExpertActivitiesModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Creating content a month in advance' ? (
            <ContentMonthAdvanceModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Ideas for content rolls' ? (
            <ContentRollsModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Script for the content roll' ? (
            <ScriptContentRollModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Content for lead magnet page' ? (
            <LeadMagnetPageModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Text ABOUT YOU on the landing page' ? (
            <AboutYouLandingPageModal onClose={() => setModalOpen(false)} />
          ) : selectedTitle === 'Mini offer - product ideas + headline and benefits' ? (
            <MiniOfferModal onClose={() => setModalOpen(false)} />
          ) : (
            <ContentModal heading={selectedTitle || 'Assistant'} onClose={() => setModalOpen(false)} onNicheComplete={() => setNicheCompleted(true)} />
          )}
        </div>
      )}
      <button
        className="fixed bottom-6 right-6 z-50 bg-[#5035f6] border-2 border-white text-white rounded-full w-14 h-14 flex items-center justify-center shadow-lg focus:outline-none cursor-pointer"
        onClick={() => setModalOpen(prev => !prev)}
        title="Open Chat/Modal"
        style={{ boxShadow: '0 4px 24px 0 rgba(80,53,246,0.15)' }}
      >
        <svg width="48" height="48" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="16" cy="16" r="16" fill="#5035f6" />
          <path d="M10 16C10 13.2386 12.6863 11 16 11C19.3137 11 22 13.2386 22 16C22 18.7614 19.3137 21 16 21C15.3812 21 14.7852 20.9172 14.2222 20.7642C13.9642 20.6952 13.6952 20.6952 13.4372 20.7642L12.2222 21.0691C11.7852 21.1792 11.4208 20.8148 11.5309 20.3778L11.8358 19.1628C11.9048 18.9048 11.9048 18.6358 11.8358 18.3778C11.0828 17.8148 10.5 16.9614 10.5 16Z" stroke="white" strokeWidth="2"/>
          <circle cx="13.5" cy="16" r="1" fill="white" />
          <circle cx="16" cy="16" r="1" fill="white" />
          <circle cx="18.5" cy="16" r="1" fill="white" />
        </svg>
      </button>
    </div>
  );
};

export default DashboardLayout; 