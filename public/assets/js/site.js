// Clínica Kramer Saúde Integrada — interações do site
(function () {
  "use strict";

  var WHATSAPP = "5521985173159";

  // Cabeçalho: linha ao rolar e menu no celular
  var topo = document.querySelector(".topo");
  var botaoMenu = document.querySelector(".menu-botao");
  if (topo) {
    var aoRolar = function () { topo.classList.toggle("rolou", window.scrollY > 8); };
    aoRolar();
    window.addEventListener("scroll", aoRolar, { passive: true });
  }
  if (topo && botaoMenu) {
    botaoMenu.addEventListener("click", function () {
      var aberto = topo.classList.toggle("aberto");
      botaoMenu.setAttribute("aria-expanded", aberto ? "true" : "false");
      botaoMenu.setAttribute("aria-label", aberto ? "Fechar menu" : "Abrir menu");
    });
    document.querySelectorAll(".menu a").forEach(function (link) {
      link.addEventListener("click", function () {
        topo.classList.remove("aberto");
        botaoMenu.setAttribute("aria-expanded", "false");
      });
    });
  }

  // Entrada suave das seções
  var itens = document.querySelectorAll(".revelar");
  if ("IntersectionObserver" in window) {
    var obs = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("visivel"); obs.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    itens.forEach(function (el) { obs.observe(el); });
  } else {
    itens.forEach(function (el) { el.classList.add("visivel"); });
  }

  // Ano no rodapé
  document.querySelectorAll("[data-ano]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Agendamento: monta a mensagem e abre o WhatsApp da clínica
  var form = document.getElementById("form-agendamento");
  if (!form) return;

  var dataInput = form.querySelector("#data");
  var hoje = new Date();
  hoje.setMinutes(hoje.getMinutes() - hoje.getTimezoneOffset());
  if (dataInput) dataInput.min = hoje.toISOString().slice(0, 10);

  // Especialidade vinda do link (?especialidade=...)
  var params = new URLSearchParams(window.location.search);
  var esp = params.get("especialidade");
  var selectEsp = form.querySelector("#especialidade");
  if (esp && selectEsp) {
    Array.prototype.forEach.call(selectEsp.options, function (o) { if (o.dataset.chave === esp) selectEsp.value = o.value; });
  }

  var telefone = form.querySelector("#telefone");
  if (telefone) {
    telefone.addEventListener("input", function () {
      var d = telefone.value.replace(/\D/g, "").slice(0, 11);
      var f = d;
      if (d.length > 2) f = "(" + d.slice(0, 2) + ") " + d.slice(2);
      if (d.length > 7) f = "(" + d.slice(0, 2) + ") " + d.slice(2, d.length - 4) + "-" + d.slice(d.length - 4);
      telefone.value = f;
    });
  }

  var erro = form.querySelector(".erro");

  function formatarData(iso) {
    var p = iso.split("-");
    var dt = new Date(Number(p[0]), Number(p[1]) - 1, Number(p[2]));
    var dias = ["domingo", "segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado"];
    return { texto: dias[dt.getDay()] + ", " + p[2] + "/" + p[1] + "/" + p[0], diaSemana: dt.getDay() };
  }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    erro.textContent = "";

    var nome = form.nome.value.trim();
    var tel = form.telefone.value.trim();
    var especialidade = form.especialidade.value;
    var modalidade = (form.querySelector("input[name=modalidade]:checked") || {}).value;
    var periodo = (form.querySelector("input[name=periodo]:checked") || {}).value;
    var data = form.data.value;
    var mensagem = form.mensagem.value.trim();
    var aceite = form.aceite.checked;

    if (!nome) { erro.textContent = "Por favor, informe seu nome."; form.nome.focus(); return; }
    if (tel.replace(/\D/g, "").length < 10) { erro.textContent = "Informe um telefone com DDD."; form.telefone.focus(); return; }
    if (!data) { erro.textContent = "Escolha o melhor dia para você."; form.data.focus(); return; }
    var info = formatarData(data);
    if (info.diaSemana === 0) { erro.textContent = "Não atendemos aos domingos. Escolha outro dia."; form.data.focus(); return; }
    if (info.diaSemana === 6 && periodo === "Tarde") { erro.textContent = "Aos sábados atendemos só pela manhã, das 8h às 12h."; return; }
    if (!aceite) { erro.textContent = "Para enviar, marque a autorização de contato."; form.aceite.focus(); return; }

    var linhas = [
      "Olá! Vim pelo site e gostaria de agendar uma consulta.",
      "",
      "*Nome:* " + nome,
      "*Telefone:* " + tel,
      "*Área de cuidado:* " + especialidade,
      "*Formato:* " + (modalidade || "Presencial"),
      "*Preferência:* " + info.texto + ", período da " + (periodo || "Manhã").toLowerCase()
    ];
    if (mensagem) linhas.push("*Observações:* " + mensagem);

    var url = "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(linhas.join("\n"));
    var ok = form.querySelector(".sucesso");
    if (ok) {
      var link = ok.querySelector("a");
      if (link) link.href = url;
      ok.hidden = false;
    }
    var janela = null;
    try { janela = window.open(url, "_blank", "noopener"); } catch (e) { janela = null; }
    if (!janela && ok) ok.querySelector("a").focus();
  });
})();
