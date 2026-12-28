/* Static legacy-link routing. No application server or AI service is involved. */
(function () {
  const script = document.currentScript;
  const base = script.dataset.base || '';
  const url = new URL(location.href);
  let path = url.pathname;
  if (base && path.startsWith(base + '/')) path = path.slice(base.length);
  if (path.endsWith('.php/')) path = path.slice(0, -1);
  else if (path.endsWith('/')) path += 'index.php';
  const keys = ['theme','publication','pb','media','case','entry','project','ip','download','catalogue','id','context','fragment'];
  const query = new URLSearchParams([...url.searchParams].filter(([key]) => keys.includes(key)).sort(([a,av],[b,bv]) => a.localeCompare(b) || av.localeCompare(bv))).toString();
  const message = document.getElementById('compatibility-status');
  fetch(base + '/route-map.json').then(response => {
    if (!response.ok) throw new Error('Route map unavailable');
    return response.json();
  }).then(map => {
    const key = path + (query ? '?' + query : '');
    if (Object.prototype.hasOwnProperty.call(map, key)) {
      location.replace(base + '/' + map[key] + url.hash);
    } else if (message) {
      message.textContent = 'This old address is not recognised. Choose a link below. / この旧URLは見つかりません。下のリンクをご利用ください。';
    }
  }).catch(() => {
    if (message) message.textContent = 'Automatic navigation is unavailable. Choose a link below. / 下のリンクをご利用ください。';
  });
})();
