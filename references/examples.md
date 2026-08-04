# Rewrite Examples

Standalone worked examples of real rewrites: each pair gives an original ("Instead of") and the preferred revision ("It should be"). Use them as concrete models of the target voice and rewrite style, not as templates to copy literally.

Caveat: the product framing in these examples (custom systems, off-the-shelf vs. bespoke positioning) reflects one brand's voice. Carry over the *style* of the edits. Never import a fact, claim, or capability from these examples into unrelated content; that would violate the no-fabrication rule in `SKILL.md`.

---

Instead of: Every intelligent document processing article on Google's first page is written by a vendor selling an intelligent document processing platform. They define the term, all the same way, and they stop being useful the moment you have real documents in front of you: a legal cover sheet scanned crooked with a stamp over the case number, an invoice whose line items wrap across two pages, a patient record where two physician names sit on one page and only one answers the question you asked.

It should be:  
Almost every intelligent document processing writeup you read is written by a vendor selling a pre-built intelligent document processing platform. They define how to use it, and they stop being useful the moment you need customization/optimization or have deep data variance in the documents: a legal cover sheet scanned crooked with a stamp over the case number, an invoice whose line items wrap across two pages, a patient admission record where two physician names sit on one page and only one answers the question you asked. With out of the box IDP you get what you get in terms of accuracy, and it either works for your use case or not.

Instead of: We build custom document processing systems, and the numbers in this article come from deployed pipelines measured against client documents rather than benchmark sets:

It should be:  
We build custom document processing systems, and the numbers you see come from real deployed pipelines measured against production client documents rather than benchmark sets:

Instead of:  
This guide covers what IDP is, the stack that produces numbers like those, the failure mode at each layer, and how to tell before you ship whether your pipeline is good enough.

It should be:  
This guide covers what IDP is, our stack that produces numbers that outperform off the shelf solutions or generic LLMs, the failure mode at each layer, and how to tell before you ship whether your pipeline is good enough.

Instead of:  
Every vendor primer describes the same five stages, and they are right about the shape. What the primers leave out is the failure mode attached to each one, which is the part that determines whether a project ships.

It should be:  
Most out of the box vendors describe the same five stages, and they are right about the shape. What they seem to leave out is the failure mode attached to each one, which is the part that determines whether a project ships.

Instead of:  
born-digital files with a clean text layer,

It should be:  
machine generated PDFs with a clean text layer,

Instead of:  
 Our legal pipeline converts PDFs to images and runs a preprocessing module that enhances

It should be:  
Systems like our legal document pipeline converts PDFs to images and runs a preprocessing module that enhances

Instead of:  
This is where most of the accuracy is won or lost. Data extraction covers OCR, layout understanding, entity recognition, and the structuring step that turns recognized text into named fields.

It should be:

This is where most of the accuracy is won or lost. Real production data extraction pipelines cover OCR, layout understanding, entity recognition, and the structuring step that turns recognized text into named fields.

Instead of:

What follows walks the stack in the order a document moves through it, from the frameworks that recover structure down to the models and validation that produce fields.

It should be:

What follows walks through the stack in the order a document usually moves through one of our custom systems, from the frameworks that recover structure down to the models and validation that produce fields.

Instead of:

### 1\. Layout-Understanding Frameworks

Layout comes first because everything downstream depends on it.

It should be:

### 1\. Layout-Understanding Frameworks

Understanding the document layout comes first because everything downstream depends on it.

