c = get_config()

c.NbConvertApp.export_format = "script"

c.FilesWriter.build_directory = ""

c.TemplateExporter.exclude_input_prompt = True

c.TemplateExporter.exclude_output_prompt = True

c.ClearOutputPreprocessor.enabled = True