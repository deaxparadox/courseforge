<div id="my-custom-iframe-container" style="display:none;"> 
<iframe
    id="my-chatbot-iframe"
    src="https://rainbow-tapioca-bbaa08.netlify.app/dashboard"
    allowfullscreen
		allow="clipboard-write"
  ></iframe>
	<button id="chatbot-toggle-btn" title="Open Chat/Modal">
		<div>
      <svg xmlns="http://www.w3.org/2000/svg" 
     width="50" height="50"
     viewBox="0 0 32 32" 
     fill="none">
  <path d="M10 16C10 13.2386 12.6863 11 16 11C19.3137 11 22 13.2386 22 16C22 18.7614 19.3137 21 16 21C15.3812 21 14.7852 20.9172 14.2222 20.7642C13.9642 20.6952 13.6952 20.6952 13.4372 20.7642L12.2222 21.0691C11.7852 21.1792 11.4208 20.8148 11.5309 20.3778L11.8358 19.1628C11.9048 18.9048 11.9048 18.6358 11.8358 18.3778C11.0828 17.8148 10.5 16.9614 10.5 16Z" 
        stroke="white" stroke-width="2"/>
  <circle cx="13.5" cy="16" r="1" fill="white" />
  <circle cx="16" cy="16" r="1" fill="white" />
  <circle cx="18.5" cy="16" r="1" fill="white" />
</svg>

		</div>
 
</button>
</div>

<style>
  #my-custom-iframe-container {
    position: fixed;
    bottom: 10px;
    right: 20px;
    z-index: 99999;
    overflow: hidden;
  }

  #my-custom-iframe-container iframe {
	width: 60vw;
    height: 90vh;
    border: none; 
  }
	/* For screen widths between 800px and 1384px */
@media (max-width: 1384px) and (min-width: 1030px) {
    #my-custom-iframe-container iframe {
        width: 70vw;
    }
}

/* For screen widths 800px and below */
@media (max-width: 1029px) {
    #my-custom-iframe-container iframe {
        width: 100vw;
    }
}
	#chatbot-toggle-btn {
    position: fixed;
    bottom: 24px; /* ~ bottom-6 */
    right: 24px;  /* ~ right-6 */
    z-index: 50;
    background-color: #5035f6;
    color: white;
    border-radius: 9999px; /* full rounded */
    width: 56px; /* ~ w-14 */
    height: 56px; /* ~ h-14 */
    display: flex;
		
    align-items: center;
    justify-content: center;
    cursor: pointer;
  }

  #chatbot-toggle-btn:focus {
    outline: none;
  }

  /* Hide iframe by default */
  #my-chatbot-iframe {
    display: none;
  }

</style>




<script>
  // Check if URL contains 'wow-courses-formula-3'
  if (window.location.href.includes('wow-courses-formula-3')) {
    document.getElementById('my-custom-iframe-container').style.display = 'block';
  }

  // URL to Topic Mapping
  const urlToTopicMap = {
	  'wow-courses-formula-3':'wow-courses-formula-3',
    'wybor-niszy': 'Choosing a Niche',
    'badanie-rynku': 'Market Research', 
    'grupa-docelowa': 'Target Group',
    'temat-kursu-a-problem-ktory-rozwiazujesz': 'The Topic of the Course and the Problem you are solving',
    '4-sposoby-generowania-pomyslu-na-kurs-online': '4 Ways to Generate an Online Course Idea',
//     'rodzaje-produktow-internetowych-na-zywo': 'Types of live online product',
//     'rodzaje-produktow-internetowych-evergreen': 'Types of evergreen internet product',
    'drabina-produktow': 'Product Ladder',
    'struktura-kursu-schemat': 'Course structure outline',
    'jak-stworzyc-strukture-pod-strone-abonamentowa': 'How to create a structure for a subscription website',
    'opakowanie-w-proces': 'Packaging in the process',
    'awatar-eksperta': 'Expert Avatar',
    '3-dzialania-eksperta': '3 expert actions',
    'expert-activities': '3 expert activities - articles, offline appearances, interviews',
    'tworzenie-kontentu-na-miesiac-wprzod': 'Creating content a month in advance',
    'content-rolls': 'Ideas for content rolls',
    'script-content': 'Script for the content roll',
    'lead-magnet': 'Content for lead magnet page',
    'podstawy-lejka-marketingowego': 'Text ABOUT YOU on the landing page',
	  'wow-ai':'wow-ai',
//     'oferta-premium': 'Mini offer',
	  'seria-filmow-merytorycznych':'A series of factual films'
	  
	  
  };

  // Function to extract topic from URL
  function extractTopicFromUrl(url) {
    var urlParts = url.split('/');
    var lastPart = urlParts[urlParts.length - 2];
    console.log('URL last part:', lastPart);
    
    if (urlToTopicMap[lastPart]) {
      return urlToTopicMap[lastPart];
    }
    
    var currentTopic = document.querySelector('.ld-topic-title');
    if (currentTopic) {
      return currentTopic.textContent.trim();
    }
    
    return null;
  }

  // Function to send message to iframe
  function sendMessageToIframe(topic) {
    var iframe = document.getElementById('my-chatbot-iframe');
    console.log('Sending message to iframe:', topic);
    console.log('Iframe element:', iframe);
    
    if (iframe && topic) {
      iframe.contentWindow.postMessage({ type: 'sidebarSelect', value: topic }, '*');
		const customerDetail=dataLayer_content;
       iframe.contentWindow.postMessage({type:'customerDetail',value:customerDetail},"*");
    }
  }

  // Track URL changes and send message
  let currentUrl = window.location.href;
  
  function checkUrlChange() {
    if (window.location.href !== currentUrl) {
      currentUrl = window.location.href;
      console.log('URL changed to:', currentUrl);
      
      setTimeout(function() {
        var topic = extractTopicFromUrl(currentUrl);
        if (topic) {
          sendMessageToIframe(topic);
        }
      }, 1000);
    }
  }

  // Check for URL changes every 500ms
  setInterval(checkUrlChange, 500);

  // NEW: Listen for iframe requests
  window.addEventListener('message', function(event) {
    if (event.data && event.data.type === 'requestInitialState') {
      console.log('Iframe requested initial state');
      var topic = extractTopicFromUrl(window.location.href);
      if (topic) {
        setTimeout(function() {
          sendMessageToIframe(topic);
        }, 500);
      }
    }
  });

  // Wait for DOM to load
  document.addEventListener('DOMContentLoaded', function() {
    // Send initial message based on current page
    setTimeout(function() {
      var initialTopic = extractTopicFromUrl(window.location.href);
      if (initialTopic) {
        sendMessageToIframe(initialTopic);
      }
    }, 1000);

    // Sabhi sidebar options ko select karo (for immediate clicks)
    var options = document.querySelectorAll('.ld-topic-title');
    options.forEach(function(option) {
      option.addEventListener('click', function() {
        var value = option.textContent.trim();
        console.log('Clicked value:', value);
        sendMessageToIframe(value);
      });
    });
  });

  // Also listen for browser back/forward buttons
  window.addEventListener('popstate', function() {
    setTimeout(function() {
      var topic = extractTopicFromUrl(window.location.href);
      if (topic) {
        sendMessageToIframe(topic);
      }
    }, 1000);
  });
	
	
  const iframe = document.getElementById("my-chatbot-iframe");
  const button = document.getElementById("chatbot-toggle-btn");

  // Show iframe on button click
  button.addEventListener("click", () => {
    iframe.style.display = "block";
  });

  // Listen for messages from iframe
  window.addEventListener("message", (event) => {
    if (event.data && event.data.type === "closeChat") {
      iframe.style.display = "none";
    }
  });
	
	

</script>