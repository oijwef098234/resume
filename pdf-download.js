// PDF로 저장
// 1) 파일을 직접 받아 저장을 시도하고
// 2) 브라우저가 다운로드를 조용히 막는 경우를 위해, 바로 아래에 "PDF 열기" 안내를 함께 띄웁니다.
(function () {
  function showNotice(button, url) {
    var old = document.querySelector('.pdf-notice');
    if (old) old.remove();
    var notice = document.createElement('div');
    notice.className = 'pdf-notice';
    notice.setAttribute('role', 'status');
    notice.innerHTML = '다운로드가 시작되지 않았다면 <a target="_blank" rel="noopener">PDF 열기</a> 후 저장해 주세요.';
    notice.querySelector('a').href = url;
    var close = document.createElement('button');
    close.type = 'button';
    close.setAttribute('aria-label', '닫기');
    close.textContent = '×';
    close.addEventListener('click', function () { notice.remove(); });
    notice.appendChild(close);
    document.body.appendChild(notice);
    setTimeout(function () { notice.remove(); }, 12000);
  }

  document.querySelectorAll('.pdf-button').forEach(function (button) {
    button.addEventListener('click', async function (event) {
      event.preventDefault();
      var url = button.href;
      var name = button.getAttribute('download') || 'document.pdf';
      showNotice(button, url);
      try {
        var response = await fetch(url, { cache: 'no-store' });
        if (!response.ok) throw new Error('HTTP ' + response.status);
        var blob = await response.blob();
        var objectUrl = URL.createObjectURL(new Blob([blob], { type: 'application/pdf' }));
        var link = document.createElement('a');
        link.href = objectUrl;
        link.download = name;
        document.body.appendChild(link);
        link.click();
        link.remove();
        setTimeout(function () { URL.revokeObjectURL(objectUrl); }, 10000);
      } catch (error) {
        window.open(url, '_blank', 'noopener');
      }
    });
  });
})();
