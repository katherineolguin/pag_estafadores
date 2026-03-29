// --------------------------------------- INPUT DOCUMENTOS/FOTOS-----------------------------------

import * as FilePond from 'filepond';

// Create a multi file upload component
const pond = FilePond.create({
  multiple: true,
  name: 'filepond',
  labelIdle: `Drag  <span class="filepond--label-action">Browse</span>`,
  // imagePreviewHeight: 170,
  // imageCropAspectRatio: '1:1',
  // imageResizeTargetWidth: 200,
  // imageResizeTargetHeight: 200,
  // stylePanelLayout: 'compact circle',
  // styleLoadIndicatorPosition: 'center bottom',
  // styleProgressIndicatorPosition: 'right bottom',
  // styleButtonRemoveItemPosition: 'left bottom',
  // styleButtonProcessItemPosition: 'right bottom',
});



// ---------------------------------------  END INPUT DOCUMENTOS/FOTOS-----------------------------------import * as FilePond from 'filepond';
    // ... otros imports de plugins ...

  //   export function inicializarFilePond() {
  //     FilePond.registerPlugin(
  //         // ... plugins ...
  //     );

  //     FilePond.create(
  //         document.getElementById('mi-input'),
  //         {
  //             // ... configuraciones ...
  //         }
  //     );
  // }