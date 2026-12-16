import sys
from subprocess import Popen, PIPE


commands = """
echo "1. Download database from The Materials Project."
echo "2. Prepare database for training."
echo "3. Train model."
echo "4. Evaluate model."
echo "5. Formula lookup."
echo "5. Predict property after applying strain to the structure."
echo "6. Predict property after changing structure atoms."
"""

end_line = 'Process has finished. If Output is not visible verify program terminal.'

class AlignnGuiHandler:
    def __init__(self):
        self.arguments = {} # make a dict for all possible command inputs
        self.process = None
        self.venv_2_path = "/home/user/Documents/Pymatgen-2026/.Sec2venv/bin/python"

    def download_db(self, arguments):
        self.arguments = arguments
        # formulas, field, filename/path
        # TODO expand commands correctly
        formulas=self.arguments['formulas']
        field=self.arguments['fields']
        filename=self.arguments['filename']
        command = "TMP_API/download_database.py"
        print('PATH VENV:')
        print(self.venv_2_path)
        print('COMMAND')
        print(command)
        print('FORMULAS')
        print(formulas)
        process = Popen(
            [self.venv_2_path, command, formulas, field, filename],
            stdout=PIPE,
            stderr=PIPE,
            text=True,
        )
        self.process = process
        stdout, stderr = process.communicate()
        print(stdout)
        print(stderr)
        print(end_line)


    def prepare_db(self):
        #$pkl_file_name $output_directory_name $training_property
        
        pass

    def train_model(self):
        pass

    def evaluate_model(self):
        pass

    def lookup_formula(self):
        pass

    def predict_property_after_strain(self):
        pass

    def predict_property_after_atom_swap(self):
        pass


