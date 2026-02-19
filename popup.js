document.getElementById('grabText').addEventListener('click', async () => {
    // 1. Get the current active tab
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

    // 2. Execute the script and WAIT for the result
    const results = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        func: () => window.getSelection().toString(), // Grabs highlighted text
    });

    // 3. Extract the result (Chrome returns an array of results)
    const grabbedText = results[0];
    console.log("Grabbed Text:", grabbedText);

    // 4. Update the HTML in your popup
    if (grabbedText) {
        const response = await fetch('http://localhost:8000/chat', {
            method: 'POST',
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: grabbedText })
        });
        const data = await response.json();
        document.getElementById('display').innerText = data.response;
    } else {
        document.getElementById('display').innerText = "Please highlight some text first!";
    }
});