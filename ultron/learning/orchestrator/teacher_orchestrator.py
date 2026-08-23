class TeacherOrchestrator:
    """
    Coordinates ULTRON's educational learning process.
    """


    def __init__(
        self,
        processor,
        curriculum,
        progress,
    ):

        self.processor = processor

        self.curriculum = curriculum

        self.progress = progress



    def teach_subject(
        self,
        subject: str,
        pdfs: list[str],
    ):

        results = []


        for pdf in pdfs:

            result = self.processor.process_pdf(
                pdf,
                subject,
            )

            results.append(
                result
            )


        self.progress.update(
            subject=subject,
            topic="document_completed",
            confidence=1.0,
        )


        return {
            "subject": subject,

            "documents": len(pdfs),

            "results": results,
        }