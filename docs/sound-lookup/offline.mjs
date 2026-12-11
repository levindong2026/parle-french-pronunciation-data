const status = document.getElementById('offline-status');

if (window.top === window && 'serviceWorker' in navigator) {
  try {
    await navigator.serviceWorker.register('./sw.js', { updateViaCache: 'none' });
    await navigator.serviceWorker.ready;
    if (!navigator.serviceWorker.controller) {
      await new Promise((resolve) => {
        navigator.serviceWorker.addEventListener('controllerchange', resolve, { once: true });
      });
    }
    status.textContent = 'Ready to use offline on this device.';
  } catch {
    status.textContent = 'Offline setup is unavailable here. The lookup still works online.';
  }
}
