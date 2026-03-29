import $ from 'jquery';
    import { inicializarFilePond } from './filepond.js';
    import { configurarEventos } from './eventos.js';

    $(function() {
        inicializarFilePond();
        configurarEventos();
    });