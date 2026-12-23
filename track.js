// 방문과 클릭 집계 (GoatCounter)
// 페이지를 열면 방문 1회, 링크나 버튼을 누르면 "click/..." 이벤트 1회가 집계됩니다.
// 본인 방문을 빼려면 사이트 주소 뒤에 #toggle-goatcounter 를 붙여 한 번 열면 됩니다.
(function () {
  var ENDPOINT = 'https://oijwef098234.goatcounter.com/count';
  if (ENDPOINT.indexOf('GOATCOUNTER_CODE') !== -1) return;
  if (navigator.webdriver || location.protocol === 'file:') return; // PDF 빌드용 자동 브라우저는 세지 않음

  var script = document.createElement('script');
  script.async = true;
  script.src = 'https://gc.zgo.at/count.js';
  script.setAttribute('data-goatcounter', ENDPOINT);
  document.head.appendChild(script);

  function label(el) {
    if (el.classList.contains('pdf-button')) return 'PDF 저장 ' + (el.getAttribute('href') || '').replace('./', '');
    if (el.classList.contains('tab')) return '탭 ' + el.textContent.trim();
    var href = el.getAttribute('href') || '';
    if (href.indexOf('mailto:') === 0) return '메일';
    try {
      var url = new URL(href, location.href);
      if (url.host === location.host) return '내부 ' + url.pathname.split('/').pop();
      return '외부 ' + url.host + url.pathname;
    } catch (e) {
      return el.textContent.trim().slice(0, 40) || '버튼';
    }
  }

  document.addEventListener('click', function (event) {
    var el = event.target.closest('a, button');
    if (!el || el.closest('.pdf-notice')) return;
    if (!window.goatcounter || !window.goatcounter.count) return;
    // 지원처별 폴더(resume-bct/, resume-i/, resume-rts/)가 구분되도록 /resume/ 뒤의 경로를 그대로 쓴다.
    var page = location.pathname.replace(/^\/resume\//, '').replace(/^\//, '');
    if (!page || page.slice(-1) === '/') page += 'index.html';
    window.goatcounter.count({
      path: 'click/' + page + '/' + label(el),
      title: label(el),
      event: true,
    });
  }, true);
})();
