from rest_framework.exceptions import ValidationError
# check the text on Class Query and Explain Not Write By AI


class QueryServices:

    def validate_title(self, value: str):
        cleaned = value.strip()

        if len(cleaned) < 15:
           
           raise ValidationError("عنوان السؤال قصير قم بعمل عنوان اطول من 15 حرف")
        return cleaned
    
    def validate_bug_text(self, value: str):
        cleaned = value.strip()

        if len(cleaned) < 50:
            raise ValidationError("أكتب وصفا أكثر وضوح")
        return cleaned

    
class ExplainServices:

    def validate_explain(self, value : str, bug_text: str | None = None):
        cleaned = value.strip()

        if len(cleaned) < 50:
            raise ValidationError("الشرح المنطقي قصير جدا لايضاح")
        
        if bug_text and cleaned.lower() == bug_text.strip().lower():
            raise ValidationError("يجب أن يضيف الشرح تحليلا مختلفا عن نص المشكلة")
        return cleaned












