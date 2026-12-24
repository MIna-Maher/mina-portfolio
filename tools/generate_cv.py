from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether, PageBreak
from pathlib import Path
out=Path(__file__).resolve().parents[1] / "dist/assets/Mina-Maher-Roufael-Public-CV.pdf"
navy=colors.HexColor("#152d40");muted=colors.HexColor("#526675");teal=colors.HexColor("#14776e")
styles={
 "name":ParagraphStyle("name",fontName="Helvetica-Bold",fontSize=26,leading=29,textColor=navy,spaceAfter=6),
 "headline":ParagraphStyle("headline",fontName="Helvetica-Bold",fontSize=11.5,leading=15,textColor=teal,spaceAfter=7),
 "contact":ParagraphStyle("contact",fontName="Helvetica",fontSize=9.2,leading=12.2,textColor=muted,spaceAfter=7),
 "section":ParagraphStyle("section",fontName="Helvetica-Bold",fontSize=11,leading=15,textColor=teal,spaceAfter=5,spaceBefore=12),
 "role":ParagraphStyle("role",fontName="Helvetica-Bold",fontSize=11.2,leading=14.5,textColor=navy,spaceAfter=3),
 "date":ParagraphStyle("date",fontName="Helvetica",fontSize=9.1,leading=12,textColor=muted,spaceAfter=5),
 "body":ParagraphStyle("body",fontName="Helvetica",fontSize=10,leading=14,textColor=colors.HexColor("#263540"),spaceAfter=6),
 "bullet":ParagraphStyle("bullet",fontName="Helvetica",fontSize=9.8,leading=13.3,textColor=colors.HexColor("#263540"),spaceAfter=4,leftIndent=10,firstLineIndent=-8),
}
story=[]
def add(value,kind="body"):story.append(Paragraph(value,styles[kind]))
def role(title,date,bullets):
 items=[Paragraph(title,styles["role"]),Paragraph(date,styles["date"])]
 items += [Paragraph("• "+i,styles["bullet"]) for i in bullets]
 items.append(Spacer(1,8));story.append(KeepTogether(items))
add("Mina Maher Roufael","name")
add("Senior Site Reliability Engineer | DevSecOps | Cloud Architecture","headline")
add('Alexandria, Egypt · Remote<br/><link href="mailto:m.maher.eng2014@gmail.com" color="#14776e">m.maher.eng2014@gmail.com</link> &nbsp; | &nbsp; <link href="https://www.linkedin.com/in/mina-maher-eng2014/" color="#14776e">LinkedIn</link> &nbsp; | &nbsp; <link href="https://github.com/MIna-Maher" color="#14776e">GitHub</link> &nbsp; | &nbsp; <link href="https://calendly.com/m-maher-eng2014" color="#14776e">Calendly</link>',"contact")
add("PROFESSIONAL SUMMARY","section")
add("Senior SRE and DevSecOps Engineer with nearly eight years of DevOps and SRE experience. Experienced in secure, scalable cloud architecture, Kubernetes, CI/CD, infrastructure as code and observability on AWS and Azure. Expanding expertise into AI infrastructure, LLMOps and production AI systems.")
add("PROFESSIONAL EXPERIENCE","section")
role("Virtasant — Senior Site Reliability Engineer","October 2023 – Present | Remote",[
 "Manage and optimize Amazon EKS infrastructure across multiple environments through Pulumi and TypeScript.",
 "Develop Tekton CI/CD pipelines and custom Kubernetes operators using Go and Bash.",
 "Use Flux GitOps, Istio service mesh and Prometheus Operator to improve declarative deployment, networking and monitoring.",
 "Configure Fluent Bit and Splunk integrations for application logging and operational troubleshooting."
])
role("Syntheia — DevSecOps Consultant (Part-time)","March 2023 – October 2023 | Remote",[
 "Deployed AI application infrastructure on Azure, including AKS, Azure Key Vault, networking, storage and PostgreSQL.",
 "Provisioned resources using Terraform; delivered supporting components including Milvus, Kafka and MinIO using Helm.",
 "Automated infrastructure, image and Helm chart delivery with GitHub Actions and Argo CD."
])
role("Rackspace Technology — Senior Cloud DevOps Engineer / Team Lead","April 2021 – October 2023",[
 "Supported AWS migration and redesign work for big data workloads using Terraform, CloudFormation, ECS, Aurora, MSK and AWS networking services.",
 "Managed Amazon EKS and delivery pipelines for an insurance client, using Helm, Jenkins, Argo CD, Artifactory and GitHub Enterprise.",
 "Implemented cloud monitoring, networking, Kubernetes RBAC, network policies, image hardening, autoscaling and stateful workload migration.",
 "Led and mentored cloud DevOps team members through technical and professional development."
])
story.append(PageBreak())
add("PROFESSIONAL EXPERIENCE (CONTINUED)","section")
role("Vodafone Intelligent Solutions (_VOIS) — DevOps Engineer / Senior DevOps Engineer","January 2019 – March 2021",[
 "Designed CI/CD pipelines and AWS, Azure and on-premises infrastructure using Terraform and Ansible.",
 "Supported application modernization from monoliths to containerized microservices with Docker and Kubernetes.",
 "Configured Prometheus, Grafana and Alertmanager for infrastructure and platform monitoring.",
 "Designed high-availability GitHub Enterprise and SonarQube architectures, including HLD and LLD documentation; partnered with security teams."
])
role("British School of Egypt — IT Systems Engineer","March 2016 – December 2018",[
 "Managed server administration, networking, firewall and endpoint security, networked storage, backup systems and data-center hardware."
])
add("TECHNICAL EXPERTISE","section")
for s in [
 "<b>Cloud:</b> AWS, Azure, exposure to GCP and DigitalOcean",
 "<b>Containers and orchestration:</b> Kubernetes, EKS, AKS, Docker, Helm, Istio, Kustomize",
 "<b>Infrastructure as code:</b> Pulumi, Terraform, Ansible, CloudFormation, AWS CDK",
 "<b>CI/CD and GitOps:</b> Tekton, Flux, Argo CD, Jenkins, GitHub Actions, Azure DevOps",
 "<b>Observability:</b> Prometheus, Grafana, Fluent Bit, Splunk, CloudWatch",
 "<b>Languages and systems:</b> Go, TypeScript, Bash, Python, Node.js, Linux, macOS, Windows",
 "<b>Security:</b> Vault, IAM, Kubernetes RBAC, network policies, secrets management"
]:add(s)
add("EDUCATION","section");add("<b>Alexandria University</b> — B.Eng., Electronics &amp; Communications Engineering, 2014")
add("CERTIFICATIONS &amp; TRAINING","section")
add("AWS Certified Solutions Architect – Associate; AWS Certified Developer – Associate; Certified Kubernetes Administrator (CKA); HashiCorp Certified: Vault Associate (002); Microsoft OpenHack.")
add("OPEN-SOURCE PROJECT","section")
add('<b>Ansible WordPress role</b> — automate installation and configuration of WordPress on a LAMP stack. <link href="https://github.com/MIna-Maher/Ansible-WordPress-Role" color="#14776e">View repository</link>.')
def footer(c,d):
 w,h=A4;c.setTitle("Mina Maher Roufael - Professional CV");c.setAuthor("Mina Maher Roufael");c.setStrokeColor(colors.HexColor("#d9e5ea"));c.line(18*mm,14*mm,w-18*mm,14*mm);c.setFillColor(muted);c.setFont("Helvetica",8.5);c.drawString(18*mm,9*mm,"Mina Maher Roufael · Public professional CV");c.drawRightString(w-18*mm,9*mm,str(d.page))
doc=SimpleDocTemplate(str(out),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=17*mm,bottomMargin=19*mm)
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(out)
