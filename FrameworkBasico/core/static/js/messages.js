// --- 1. LÓGICA DO CARREGAMENTO DA PÁGINA ---
window.addEventListener('DOMContentLoaded', () => {
  const msgElement = document.getElementById('msgCarregamento');

  // 1. Aguarda 2 segundos (2000ms) após o load da página para MOSTRAR o alerta
  setTimeout(() => {
    msgElement.classList.add('visible'); // Desliza para dentro

    // 2. Aguarda mais 3 segundos com a mensagem visível antes de começar a ESCONDER
    setTimeout(() => {
      msgElement.classList.remove('visible'); // Desliza para fora

      // 3. Deleta o elemento do HTML após a animação de saída terminar (400ms)
      setTimeout(() => msgElement.remove(), 400);
    }, 3000);

  }, 1000);
});


// --- 2. LÓGICA DE DISPARO POR BOTÃO ---
document.getElementById('btnDisparar').addEventListener('click', () => {
  const container = document.getElementById('flashContainer');

  // 1. Cria o elemento dinamicamente
  const novaMsg = document.createElement('div');
  novaMsg.className = 'flash-message';
  novaMsg.innerText = 'Mensagem acionada pelo botão!';

  // 2. Coloca no container
  container.appendChild(novaMsg);

  // 3. Força um micro-tempo para o CSS perceber a mudança e animar a entrada
  setTimeout(() => novaMsg.classList.add('visible'), 10);

  // 4. Desliza para fora e deleta após 3 segundos
  setTimeout(() => {
    novaMsg.classList.remove('visible');
    setTimeout(() => novaMsg.remove(), 400);
  }, 3000);
});
