import { jsPDF } from 'jspdf';
import html2canvas from 'html2canvas';
import type { PatientData } from '../demo/realisticPatientData';

export async function exportElectronicMedicalRecord(patient: PatientData, elementId: string = 'analysis-page') {
  const pdf = new jsPDF('p', 'mm', 'a4');
  const pageWidth = pdf.internal.pageSize.getWidth();
  let y = 10;

  const addText = (text: string, size = 10, style: 'normal' | 'bold' = 'normal', color: [number, number, number] = [0,0,0]) => {
    pdf.setFontSize(size);
    pdf.setFont('helvetica', style);
    pdf.setTextColor(...color);
    const lines = pdf.splitTextToSize(text, pageWidth - 20);
    pdf.text(lines, 10, y);
    y += lines.length * (size * 0.352778) + 2;
  };

  const addSection = (title: string) => {
    y += 4;
    addText(title, 12, 'bold', [0, 100, 200]);
  };

  // Title
  addText('RE:BOOT Electronic Medical Record', 18, 'bold', [0, 150, 230]);
  addText(`Patient ID: ${patient.patientId}`, 11);
  addText(`Board: ${patient.boardName}`, 11);
  addText(`Status: ${patient.status}`, 11);
  addText(`Life Index: ${patient.lifeIndex}%`, 11);
  addText(`Date: ${new Date().toLocaleString()}`, 11);

  // 1. Component Detection Report
  addSection('1. Component Detection Report');
  patient.components.forEach((c, i) => {
    addText(`${i+1}. ${c.name} (${c.type}) - ${c.role} - ${c.subsystem || 'N/A'} - Confidence: ${c.confidence}% - Health: ${c.status}`, 9);
  });

  // 2. Life Score & Vitals
  addSection('2. Life Score & Subsystem Vitals');
  addText(`Electronic Life Index: ${patient.lifeIndex}%`, 10);
  patient.vitals.forEach(v => addText(`${v.name}: ${v.score}%`, 9));

  // 3. Subsystem Health
  addSection('3. Subsystem Health');
  patient.subsystems.forEach(s => addText(`${s.name}: ${s.status} (${s.components.join(', ')})`, 9));

  // 4. Fault Diagnosis
  addSection('4. Fault Diagnosis');
  const d = patient.diagnosis;
  addText(`Observation: ${d.observation}`, 9);
  addText(`Affected Component: ${d.affectedComponent}`, 9);
  addText(`Severity: ${d.severity}`, 9);
  addText(`Probability: ${d.probability}%`, 9);
  addText('Reasoning:', 9);
  d.reasoning.forEach(r => addText(`- ${r}`, 8));

  // 5. Repair Procedure
  addSection('5. Repair Procedure');
  patient.repairPlan.steps.forEach((step, i) => addText(`${i+1}. ${step}`, 9));
  addText('Preserve:', 9);
  patient.repairPlan.preserve.forEach(p => addText(`- ${p}`, 8));

  // 6. Second Life Recommendation
  addSection('6. Second Life Recommendation');
  const sl = patient.secondLife;
  addText(`Recommendation: ${sl.recommendation}`, 9);
  addText(`Compatibility: ${sl.compatibility}%`, 9);
  addText(`Alternative: ${sl.alternative}`, 9);
  addText('Recovered Capabilities:', 9);
  sl.recoveredCapabilities.forEach(c => addText(`- ${c}`, 8));

  // 7. Circular Impact
  addSection('7. Circular Economy Impact');
  addText('PCB saved from e-waste: 1 unit', 9);
  addText('Estimated e-waste prevented: ~350g', 9);
  addText('Components recovered: ' + patient.components.filter(c=>c.status!=='Critical').length, 9);
  addText('SDGs addressed: SDG 9 (Industry, Innovation), SDG 12 (Responsible Consumption), SDG 13 (Climate Action)', 9);

  // Optionally capture a screenshot of the analysis page
  try {
    const element = document.getElementById(elementId);
    if (element) {
      const canvas = await html2canvas(element, { scale: 2, useCORS: true });
      const imgData = canvas.toDataURL('image/png');
      const imgWidth = pageWidth - 20;
      const imgHeight = (canvas.height * imgWidth) / canvas.width;
      if (y + imgHeight > 270) { pdf.addPage(); y = 10; }
      pdf.addImage(imgData, 'PNG', 10, y, imgWidth, imgHeight);
    }
  } catch (e) {
    console.warn('Could not capture screenshot for PDF', e);
  }

  pdf.save(`REBOOT_EMR_${patient.patientId}.pdf`);
}