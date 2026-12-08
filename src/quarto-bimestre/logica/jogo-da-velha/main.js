const quadrado = document.querySelector(".quadrado")

let x = 0;
let y = 0;
function movimentacao_quadrado(dx, dy) {
    x += dx;
    y += dy;
    quadrado.style.transform = `translate(${x}px, ${y}px)`;
}