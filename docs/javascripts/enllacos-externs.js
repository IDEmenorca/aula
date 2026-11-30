/* =========================================================================
   Aula IDE Menorca — enllaços externs en una pestanya nova

   Tot enllaç que porta fora de l'Aula (un altre domini) s'obre en una
   pestanya nova. Els enllaços al curs i als manuals s'obren a la mateixa.

   El tema té la navegació instantània activada: les pàgines es canvien sense
   recarregar. Per això es torna a aplicar cada vegada que el tema emet
   document$.
   ========================================================================= */
(function () {
  "use strict";

  function marcaExterns() {
    var enllacos = document.querySelectorAll("a[href]");
    for (var i = 0; i < enllacos.length; i++) {
      var a = enllacos[i];
      if (a.protocol !== "http:" && a.protocol !== "https:") continue;
      if (a.hostname === window.location.hostname) continue;
      a.setAttribute("target", "_blank");
      a.setAttribute("rel", "noopener noreferrer");
    }
  }

  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(marcaExterns);
  } else {
    document.addEventListener("DOMContentLoaded", marcaExterns);
  }
})();
