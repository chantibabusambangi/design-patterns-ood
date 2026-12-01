from abc import ABC, abstractmethod


# 1. Subject: shared interface
class Document(ABC):

    @abstractmethod
    def read(self, user_role: str) -> str:
        pass


# 2. Real Subject: actual confidential document
class ConfidentialDocument(Document):

    def __init__(self, title: str, content: str) -> None:
        self.title = title
        self._content = content

    def read(self, user_role: str) -> str:
        return f"[{self.title}]\n{self._content}"


# 3. Proxy: checks authorization before delegating to ConfidentialDocument
class DocumentProxy(Document):

    def __init__(self, real_document: ConfidentialDocument, allowed_roles: set[str]) -> None:
        self._real_document = real_document
        self._allowed_roles = allowed_roles

    def read(self, user_role: str) -> str:
        if user_role not in self._allowed_roles:
            raise PermissionError(f"Role '{user_role}' is not authorized to read '{self._real_document.title}'.")
        return self._real_document.read(user_role)


if __name__ == "__main__":
    raw_doc = ConfidentialDocument("Q4 Payroll", "Salary bands and bonus allocations...")
    doc: Document = DocumentProxy(raw_doc, allowed_roles={"hr", "admin"})

    print(doc.read("hr"))

    try:
        doc.read("intern")
    except PermissionError as exc:
        print(f"Blocked: {exc}")