(function () {
  var toggle = document.querySelector("[data-nav-toggle]");
  var nav = document.querySelector("[data-nav]");

  if (toggle && nav) {
    function setOpen(open) {
      nav.classList.toggle("is-open", open);
      document.body.classList.toggle("nav-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.textContent = open ? "Close" : "Menu";
      if (open) {
        var first = nav.querySelector("a");
        if (first) first.focus();
      }
    }

    toggle.addEventListener("click", function () {
      setOpen(!nav.classList.contains("is-open"));
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setOpen(false);
        toggle.focus();
      }
    });
  }

  var dialog = document.querySelector("[data-lightbox]");
  if (!dialog) return;

  var items = Array.prototype.slice.call(document.querySelectorAll("[data-lightbox-src]"));
  var img = dialog.querySelector("img");
  var title = dialog.querySelector("[data-lb-title]");
  var meta = dialog.querySelector("[data-lb-meta]");
  var index = 0;
  var opener = null;

  function show(next) {
    if (!items.length) return;
    var opening = !dialog.open;
    index = (next + items.length) % items.length;
    var el = items[index];
    if (opening) opener = el;
    var source = el.querySelector("img");
    if (source && source.naturalWidth) {
      img.style.aspectRatio = source.naturalWidth + " / " + source.naturalHeight;
    }
    img.src = el.getAttribute("data-lightbox-src");
    img.alt = el.getAttribute("data-lightbox-title") || "";
    title.textContent = el.getAttribute("data-lightbox-title") || "";
    meta.textContent = el.getAttribute("data-lightbox-meta") || "";
    if (opening) {
      dialog.showModal();
      dialog.querySelector("[data-lb-close]").focus();
    }
  }

  items.forEach(function (el, i) {
    el.addEventListener("click", function () {
      show(i);
    });
  });

  dialog.querySelector("[data-lb-close]").addEventListener("click", function () {
    dialog.close();
  });
  dialog.querySelector("[data-lb-prev]").addEventListener("click", function () {
    show(index - 1);
  });
  dialog.querySelector("[data-lb-next]").addEventListener("click", function () {
    show(index + 1);
  });

  dialog.addEventListener("click", function (event) {
    if (event.target !== dialog) return;
    var rect = dialog.getBoundingClientRect();
    var inside = event.clientX >= rect.left && event.clientX <= rect.right && event.clientY >= rect.top && event.clientY <= rect.bottom;
    if (!inside) dialog.close();
  });

  dialog.addEventListener("keydown", function (event) {
    if (event.key === "ArrowRight") {
      event.preventDefault();
      show(index + 1);
    }
    if (event.key === "ArrowLeft") {
      event.preventDefault();
      show(index - 1);
    }
  });

  dialog.addEventListener("close", function () {
    img.removeAttribute("src");
    if (opener) opener.focus();
  });
})();
