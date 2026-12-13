// Добавляет справочник в раздаточный PDF и заменяет ссылки временного сервера.
import { readFile, writeFile, rename } from 'node:fs/promises'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { PDFDocument, PDFHexString, PDFName, PDFString } from 'pdf-lib'

const root = path.dirname(fileURLToPath(import.meta.url))
const examples = path.join(root, 'public', 'examples')
const sources = ['oop_examples.py', 'flow_model.py', 'operator_examples.py']
const name = PDFName.of

// В PDF закладки открывают те же разделы, что и заглавные слайды в Slidev.
async function addChapters(doc, lecture, appendix) {
  const source = await readFile(path.join(root, 'slides.md'), 'utf8')
  const parts = source.split(/^---[ \t]*\r?$/m)
  const chapters = []
  let slide = 0
  for (const [index, part] of parts.entries()) {
    const title = part.match(/^# (.+)$/m)?.[1].trim()
    if (!title && !part.includes('class="cover-bg"')) continue
    if (title && /^class: chapter\b/m.test(parts[index - 1])) {
      chapters.push({title, page: lecture[slide]})
    }
    slide++
  }
  if (slide !== lecture.length || !chapters.length) {
    throw new Error('Проверьте заголовки разделов и число слайдов перед сборкой PDF')
  }
  chapters.push({title: 'Справочник по перегрузке операторов', page: appendix[0]})
  const ctx = doc.context
  const outline = ctx.nextRef()
  const refs = chapters.map(() => ctx.nextRef())
  for (const [i, {title, page}] of chapters.entries()) {
    const bookmark = ctx.obj({
      Title: PDFHexString.fromText(title),
      Parent: outline,
      Dest: [page.ref, 'Fit'],
    })
    if (i > 0) bookmark.set(name('Prev'), refs[i - 1])
    if (i + 1 < refs.length) bookmark.set(name('Next'), refs[i + 1])
    ctx.assign(refs[i], bookmark)
  }
  ctx.assign(outline, ctx.obj({
    Type: 'Outlines', Count: refs.length, First: refs[0], Last: refs.at(-1),
  }))
  doc.catalog.set(name('Outlines'), outline)
}

async function assemble(filename) {
  const target = path.resolve(filename)
  const doc = await PDFDocument.load(await readFile(target))
  const marked = name('Lecture12Handout')
  if (doc.catalog.has(marked)) return

  const lecture = doc.getPages()
  const ref = await PDFDocument.load(await readFile(path.join(examples, 'operators.pdf')))
  const pages = await doc.copyPages(ref, ref.getPageIndices())
  for (const page of pages) doc.addPage(page)
  await addChapters(doc, lecture, pages)
  for (const src of sources) {
    await doc.attach(await readFile(path.join(examples, src)), src, {mimeType: 'text/plain'})
  }
  await doc.flush()
  const files = doc.catalog.lookup(name('Names')).lookup(name('EmbeddedFiles')).lookup(name('Names'))
  const fileRefs = new Map()
  for (let i = 0; i < files.size(); i += 2) {
    fileRefs.set(files.lookup(i).decodeText(), files.get(i + 1))
  }
  const blank = doc.context.register(doc.context.formXObject([], {BBox: [0, 0, 1, 1]}))
  for (const page of lecture) {
    const annots = page.node.Annots()
    for (let i = 0; annots && i < annots.size(); i++) {
      const link = annots.lookup(i)
      const uri = link.lookup(name('A'))?.lookup(name('URI'))?.decodeText()
      if (!uri) continue
      const {hostname, pathname} = new URL(uri)
      if (!['localhost', '127.0.0.1'].includes(hostname) || !pathname.includes('/examples/')) continue
      const file = path.posix.basename(pathname)
      if (file === 'operators.pdf') {
        link.delete(name('A'))
        link.set(name('Dest'), doc.context.obj([pages[0].ref, 'Fit']))
      } else if (fileRefs.has(file)) {
        link.delete(name('A'))
        link.set(name('Subtype'), name('FileAttachment'))
        link.set(name('FS'), fileRefs.get(file))
        link.set(name('Contents'), PDFString.of(file))
        link.set(name('AP'), doc.context.obj({N: blank}))
      }
    }
  }
  doc.catalog.set(marked, doc.context.obj(true))
  const temp = target + '.assembling'
  await writeFile(temp, await doc.save())
  await rename(temp, target)
}

for (const filename of process.argv.slice(2)) await assemble(filename)
