import ReactMarkdown from 'react-markdown'
import report from '../../../backend/Wine_Quality_Report.md?raw'
import images from '../charts'

function Chart({src, alt}) {
  return <img src={images[src]} alt={alt} className="my-6 rounded-xl" />
}

export default function ReportDocs() {
  return <article className="report panel max-w-4xl mx-auto">
    <button className="btn-primary mb-6 print:hidden" onClick={() => window.print()}>Print / Save PDF</button>
    <ReactMarkdown components={{img:Chart}}>{report}</ReactMarkdown>
  </article>
}
