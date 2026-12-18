document.getElementById('summarize').addEventListener('click', async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  const resultDiv = document.getElementById('result');
  resultDiv.textContent = 'Summarizing...';
  
  try {
    const response = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: () => document.body.innerText.slice(0, 5000)
    });
    const pageText = response[0].result;
    
    // Placeholder: In production, call your backend or API
    // For demo: simple truncation summary
    const summary = pageText.slice(0, 300) + '... (Add API key for real AI summary)';
    resultDiv.textContent = summary;
  } catch (e) {
    resultDiv.textContent = 'Error: ' + e.message;
  }
});

document.getElementById('upgrade').addEventListener('click', () => {
  chrome.tabs.create({ url: 'https://gumroad.com/your-pro-link' });
});