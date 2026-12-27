import unittest


from jacobsjsonschema.draft4 import JsonSchemaValidationError, Validator


class TestValidate(unittest.TestCase):

    def test_integer_error_includes_value(self):
        validator = Validator({"type": "integer"})
        with self.assertRaises(JsonSchemaValidationError) as error:
            validator.validate(1.5)
        self.assertEqual(str(error.exception), "The value '1.5' is not an integer")

    def test_lazy_integer_error_includes_value(self):
        validator = Validator({"type": "integer"}, lazy_error_reporting=True)
        self.assertFalse(validator.validate(True))
        self.assertEqual(validator.get_errors(), ["The value 'True' is not an integer"])

    def test_draft4(self):
        data = {
            "foo": "bar",
            "bar": 10,
        }
        schema = {
            "type": "object",
            "properties": {
                "foo": {
                    "type": "string",
                    "enum": [
                        "bar",
                        "fred",
                    ],
                    "maxLength": 10,
                    "minLength": 1,
                },
                "bar": {"type": "integer", "minimum": 1, "maximum": 10},
            },
            "required": ["foo"],
            "anyOf": [{"type": "object"}],
            "allOf": [{"type": "object"}],
            "oneOf": [
                {"type": "string"},
                {"type": "object"},
            ],
            "not": {"type": "integer"},
        }
        validator = Validator(schema, lazy_error_reporting=False)
        self.assertTrue(validator.validate(data))
