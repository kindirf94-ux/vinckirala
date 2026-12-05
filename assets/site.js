(function () {
  "use strict";
  var WA = "905453399786";

  // mobil menü
  var burger = document.querySelector(".vr-burger");
  var nav = document.getElementById("vr-nav");
  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { nav.classList.remove("is-open"); burger.setAttribute("aria-expanded", "false"); }
    });
  }

  // Google Ads dönüşümleri
  var AW = "AW-10934840005";
  var DON = { tel: "MrAdCK3agsYdEMXVkd4o", wa: "1YrDCKjbgsYdEMXVkd4o", form: "mir-CKvbgsYdEMXVkd4o" };
  var donusum = function (tur) {
    if (typeof window.gtag === "function") window.gtag("event", "conversion", { send_to: AW + "/" + DON[tur], value: 1.0, currency: "TRY" });
  };
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a) return;
    var h = a.getAttribute("href");
    if (h.indexOf("tel:") === 0) donusum("tel");
    else if (h.indexOf("wa.me/") !== -1 || h.indexOf("api.whatsapp.com") !== -1) donusum("wa");
  }, true);

  // yıl
  document.querySelectorAll("[data-yil]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // teklif formu -> WhatsApp mesajı
  var form = document.getElementById("vr-teklif");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var tel = form.elements.tel;
      var wrap = tel.closest("label");
      var digits = tel.value.replace(/\D/g, "").replace(/^90/, "").replace(/^(?!0)/, "0");
      if (tel.value.trim() && !/^05\d{9}$/.test(digits)) {
        wrap.classList.add("is-bad"); tel.focus(); return;
      }
      wrap.classList.remove("is-bad");
      var v = function (n) { var f = form.elements[n]; return f && f.value ? f.value.trim() : ""; };
      var satir = ["Merhaba, vinç kiralama için teklif almak istiyorum."];
      var ekle = function (etiket, deger, ek) { if (deger) satir.push(etiket + ": " + deger + (ek || "")); };
      ekle("Ad / Firma", v("ad"));
      ekle("Telefon", v("tel"));
      ekle("Hizmet", v("hizmet"));
      ekle("Yük ağırlığı", v("ton"), " ton");
      ekle("Kaldırma yüksekliği", v("metre"), " m");
      ekle("İlçe", v("ilce"));
      ekle("Tarih", v("tarih"));
      ekle("İş tanımı", v("is"));
      donusum("form");
      window.open("https://wa.me/" + WA + "?text=" + encodeURIComponent(satir.join("\n")), "_blank", "noopener");
    });
  }

  // galeri ışık kutusu
  var lb = document.getElementById("vr-lb");
  var links = Array.prototype.slice.call(document.querySelectorAll("[data-lb]"));
  if (lb && links.length && typeof lb.showModal === "function") {
    var img = lb.querySelector("img"), cap = lb.querySelector("p"), idx = 0;
    var show = function (i) {
      idx = (i + links.length) % links.length;
      var a = links[idx];
      img.src = a.getAttribute("href");
      img.alt = a.querySelector("img").alt;
      cap.textContent = a.querySelector("img").alt;
    };
    links.forEach(function (a, i) {
      a.addEventListener("click", function (e) { e.preventDefault(); show(i); lb.showModal(); });
    });
    lb.querySelector(".vr-lb-x").addEventListener("click", function () { lb.close(); });
    lb.querySelector(".vr-lb-n").addEventListener("click", function () { show(idx + 1); });
    lb.querySelector(".vr-lb-p").addEventListener("click", function () { show(idx - 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.open) return;
      if (e.key === "ArrowRight") show(idx + 1);
      if (e.key === "ArrowLeft") show(idx - 1);
    });
  }
})();
