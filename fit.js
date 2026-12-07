// 어느 화면에서 보든 같은 비율(여백, 줄바꿈)로 보이도록 페이지 전체를 확대·축소합니다.
// <html data-design="기준 화면 폭">: 그 폭에서 디자인한 그대로를 실제 화면 폭에 맞춥니다.
// 좁은 화면(모바일·태블릿)은 style.css의 반응형 레이아웃을 그대로 씁니다.
(function () {
  var root = document.documentElement;
  var design = Number(root.getAttribute('data-design')) || 1490;
  var MIN_WIDTH = 900;
  function fit() {
    var width = window.innerWidth;
    root.style.zoom = width >= MIN_WIDTH ? String(width / design) : '';
  }
  fit();
  window.addEventListener('resize', fit);
})();
