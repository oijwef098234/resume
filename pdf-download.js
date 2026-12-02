// PDF로 저장: 파일을 직접 받아서 저장합니다.
// 브라우저가 다운로드를 막으면 같은 탭에서 PDF를 열어, 브라우저의 저장 기능으로 받을 수 있게 합니다.
(function () {
  document.querySelectorAll('.pdf-button').forEach(function (button) {
    button.addEventListener('click', async function (event) {
      event.preventDefault();
      var url = button.href;
      var name = button.getAttribute('download') || 'document.pdf';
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
        window.location.href = url;
      }
    });
  });
})();
