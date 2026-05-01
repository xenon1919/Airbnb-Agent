document.getElementById('run').addEventListener('click', async () => {
  const prompt = document.getElementById('prompt').value;
  const outEl = document.getElementById('output');
  outEl.textContent = 'Running... (this may start MCP servers)';

  try {
    const resp = await fetch('/api/run', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt }),
    });
    const data = await resp.json();
    outEl.textContent = data.output;
  } catch (err) {
    outEl.textContent = 'Error: ' + err;
  }
});
