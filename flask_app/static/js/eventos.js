document.getElementById("profile-image").ondblclick = function () {
  // Obtener el modal
  const modal = document.getElementById("image-modal");

  // Mostrar el modal
  modal.style.display = "block";
};



// Agregar evento al botón de cancelar
document.getElementById("cancel-button").onclick = function () {
  // Cerrar el modal
  const modal = document.getElementById("image-modal");
  modal.style.display = "none";
};


// ----------------------------PANELES CON PESTAÑAS --------------------

document.addEventListener('DOMContentLoaded', function() {
  // Obtener todas las pestañas y paneles
  const tabs = document.querySelectorAll('.tabs li');
  const panels = document.querySelectorAll('.tab-panel');

  
  // Mostrar por defecto el panel de seguimiento
  // panels[0].style.display = 'block';
  tabs[0].classList.add('selected');

  // Agregar un evento de clic a cada pestaña
  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => {
      // Remover la clase 'selected' de todas las pestañas
      tabs.forEach(tab => tab.classList.remove('selected'));
      // Agregar la clase 'selected' a la pestaña clicada
      tab.classList.add('selected');

      // Mostrar el panel correspondiente y ocultar los demás
      panels.forEach(panel => {
        if (index === Array.from(panels).indexOf(panel)) {
          panel.style.display = 'block';
        } else {
          panel.style.display = 'none';
        }
      });
    });
  });
});


// ------------------------- VISOR PDF EN PESTAÑAS CON JAVASCRIPT--------------------

document.getElementById('pdfInput').addEventListener('change', function (event) {
  const file = event.target.files[0];
  
  if (file) {
      const pdfViewer = document.getElementById('pdfViewer');

      pdfjsLib.getDocument(URL.createObjectURL(file)).promise.then(pdfDocument => {
          const pdfPageViewer = new pdfjsViewer.PDFPageViewer({
              container: pdfViewer
          });

          pdfPageViewer.setDocument(pdfDocument);
      });
  }
});
// -------------------------END CON JAVASCRIPT------------------------------

// -------------------- NAVBAR HAMBURGESA------------------------------
// Obtener elementos
const container_xl = document.querySelector('.container-xl'); // Selector de clase (corregido)
const navbarToggle = document.querySelector('.navbar-toggler');
const navbarToggleExternalContent = document.getElementById('navbarToggleExternalContent');

// Función para abrir o cerrar el menú
function toggleMenu() {
    container_xl.classList.toggle('menu-open'); // Toggle la clase 'menu-open' en el container_xl
    navbarToggleExternalContent.classList.toggle('show'); // Toggle la clase 'show' en el menú
}

// Evento click en el botón de hamburguesa
navbarToggle.addEventListener('click', toggleMenu);

// Cerrar el menú si se hace clic fuera del menú (mejorado)
container_xl.addEventListener('click', function(event) {
    if (container_xl.classList.contains('menu-open') && !navbarToggleExternalContent.contains(event.target) && !navbarToggle.contains(event.target)) {
        toggleMenu();
    }
});

// Evitar que el menú se cierre al hacer clic dentro del menú
navbarToggleExternalContent.addEventListener('click', function(event) {
    event.stopPropagation(); // Evita que el evento click llegue al container_xl
});



// ----------------------------- END NAVBAR HAMBURGUESA-------------------------------


