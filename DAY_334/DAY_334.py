from collections import deque

printer_queue = deque()

printer_queue.append("Assignment.pdf")
printer_queue.append("Notes.docx")
printer_queue.append("Project_report.pdf")

print("Printer Queue:", list(printer_queue))

if len(printer_queue) > 0:
    printed = printer_queue.popleft()
    print("Printing:", printed)
else:
    print("No documents to print")

print("Updated Queue:", list(printer_queue))
