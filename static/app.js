document.querySelector('#record').addEventListener('submit', async (event) => {
  event.preventDefault();
  const message = document.querySelector('#message');
  try {
    const response = await fetch('/api/deployments', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(Object.fromEntries(new FormData(event.target)))});
    if (response.ok) location.reload();
    else message.textContent = (await response.json()).error;
  } catch { message.textContent = 'Request failed. Please try again.'; }
});
