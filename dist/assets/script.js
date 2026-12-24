(() => {
  const menu = document.querySelector('.menu-toggle'), links = document.getElementById('links');
  function shutMenu(){links.classList.remove('open');menu.setAttribute('aria-expanded','false')}
  menu.addEventListener('click',()=>{const open=links.classList.toggle('open');menu.setAttribute('aria-expanded',String(open))});
  links.querySelectorAll('a').forEach(a=>a.addEventListener('click',shutMenu));
  document.addEventListener('keydown',e=>{if(e.key==='Escape')shutMenu()});
  const expand=document.getElementById('expand-all'), roles=[...document.querySelectorAll('.role details')];
  function syncExpand(){const all=roles.every(r=>r.open);expand.setAttribute('aria-pressed',String(all));expand.textContent=all?'Collapse all roles −':'Expand all roles +'}
  expand.addEventListener('click',()=>{const all=roles.every(r=>r.open);roles.forEach(r=>r.open=!all);syncExpand()});
  roles.forEach(r=>r.addEventListener('toggle',syncExpand));
  document.querySelectorAll('.filter').forEach(button=>button.addEventListener('click',()=>{
    const f=button.dataset.filter;
    document.querySelectorAll('.filter').forEach(b=>{b.classList.toggle('active',b===button);b.setAttribute('aria-pressed',String(b===button))});
    document.querySelectorAll('.project').forEach(card=>card.hidden=f!=='all'&&!card.dataset.category.split(' ').includes(f));
  }));
  const cases={
    eks:{title:'Multi-cluster Kubernetes management',challenge:'Operate cloud-native workloads across multiple environments while keeping infrastructure changes consistent, maintainable and reviewable.',approach:'Manage EKS infrastructure as code with Pulumi and TypeScript. Use Flux for declarative Kubernetes configuration, and integrate Istio for service networking and Prometheus for metrics. Automate repetitive platform tasks with Go and Tekton.',result:'A repeatable, code-first operating model for managing cloud infrastructure and application delivery. Specific client architecture and operational figures are intentionally omitted.'},
    ai:{title:'Cloud platform for AI applications',challenge:'Provide secure and maintainable Azure infrastructure for AI application services and their data dependencies.',approach:'Use Terraform to provision AKS, networks, Azure Key Vault, storage and PostgreSQL. Deploy supporting services such as Milvus, MinIO and Kafka through Helm; automate builds and publishing with GitHub Actions and manage application deployment via Argo CD.',result:'A declaratively managed platform for deploying AI applications and their supporting services. This work focused on infrastructure and delivery, not model development.'},
    resource:{title:'Kubernetes resource optimization',challenge:'CI workload resource requirements can vary substantially. Static resource requests may be inefficient or insufficient.',approach:'Build a Go service using historical Prometheus metrics to derive resource recommendations, and integrate it with Kyverno policies for Tekton TaskRuns. Validate mutations and avoid changes to running workloads.',result:'A policy-driven mechanism that applies workload resource recommendations at creation time. No measured savings or client-specific data are disclosed.'},
    obs:{title:'Cloud-native observability',challenge:'Engineers need actionable visibility into platform and application behavior across environments.',approach:'Use Prometheus Operator to collect metrics and enable monitoring, and configure Fluent Bit to route application logs into Splunk. Use relevant alert rules and dashboards to monitor infrastructure and workload health.',result:'A shared metrics and logging foundation supporting detection, troubleshooting and day-to-day platform operations.'},
    cicd:{title:'Declarative CI/CD and GitOps',challenge:'Manual and inconsistent infrastructure or application deployments create avoidable operational overhead.',approach:'Implement automated Tekton and GitHub Actions workflows, produce container images and Helm charts, and use GitOps controllers including Flux and Argo CD for declarative deployment.',result:'Version-controlled deployment workflows and repeatable release processes across Kubernetes-based projects.'}
  };
  const dialog=document.getElementById('case-dialog');
  document.querySelectorAll('[data-project]').forEach(b=>b.addEventListener('click',()=>{
    const item=cases[b.dataset.project];document.getElementById('case-title').textContent=item.title;
    const body=document.getElementById('case-body');body.replaceChildren();
    for(const [heading,value] of [['Challenge',item.challenge],['Approach',item.approach],['Outcome',item.result]]){const h=document.createElement('h3');h.textContent=heading;const p=document.createElement('p');p.textContent=value;body.append(h,p)}
    dialog.showModal();
  }));
  dialog.querySelectorAll('.close,.close-bottom').forEach(b=>b.addEventListener('click',()=>dialog.close()));
  dialog.addEventListener('click',e=>{if(e.target===dialog){const bounds=dialog.getBoundingClientRect();if(e.clientX<bounds.left||e.clientX>bounds.right||e.clientY<bounds.top||e.clientY>bounds.bottom)dialog.close()}});
  document.getElementById('year').textContent=new Date().getFullYear();
  if('IntersectionObserver' in window){const navLinks=[...links.querySelectorAll('a')];const sections=navLinks.map(a=>document.querySelector(a.getAttribute('href'))).filter(Boolean);
  const observer=new IntersectionObserver(entries=>{entries.forEach(e=>{if(e.isIntersecting){navLinks.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+e.target.id))}})},{rootMargin:'-15% 0px -60% 0px'});sections.forEach(s=>observer.observe(s));}
})();
