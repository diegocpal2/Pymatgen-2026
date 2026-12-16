import sys
import tkinter as tk
from tkinter import ttk

from alignn_handler import AlignnGuiHandler

command_list = {
    "Download database from The Materials Project.": 1,
    "Prepare database for training.": 2,
    "Train model.": 3,
    "Evaluate model.": 4,
    "Formula lookup.": 5,
    "Predict property after applying strain to the structure.": 6,
    "Predict property after changing structure atoms.": 7,
}




class GUI_functions():
    def __init__(self, root, handler):
        self.handler = handler
        self.root = root
        self.arguments = False
        self.selected_argument = ''
        self.define_arg_box()
        self.define_input_frame()
        self.define_formulas_input()
        self.define_fields_input()
        self.define_filename_input()
        self.define_main_button_frame()
        self.define_text_box()
        self.define_command_selector()
        self.define_output_directory()
        self.define_training_property()

    def refresh_app(self):
        self.pack_command_selector()
        self.pack_input_frame()
        self.pack_main_button_frame()
        self.pack_text_box()
        self.switcher()
        self.draw_arg_box()



    def switcher(self):
        self.root.switch = tk.Button(text="butone",
                                     command=self.button_click)
        self.root.switch.pack()
        
    def button_click(self):
        if self.arguments:
            self.arguments = False
        else:
            self.arguments = True
        self.draw_arg_box()

    def define_command_selector(self):
        insert_position = tk.END
        pack_side = tk.LEFT
        list_width = 100
        commands = [command_name for command_name in command_list.keys()]
        self.root.command_selector = ttk.Combobox(self.root, width=list_width, values=commands)
        self.root.command_selector.current(0)
        self.root.command_selector.bind("<<ComboboxSelected>>", self.combobox_selection)

    def pack_command_selector(self):
        self.root.command_selector.pack()
        self.selected_argument = self.root.command_selector.get()

    def combobox_selection(self, event_object):
        print(type(event_object))
        self.selected_argument = self.root.command_selector.get()
        self.pack_input_frame()
                

    def define_input_frame(self):
        self.root.input_frame = tk.Frame(self.root, bg="blue")

    def pack_input_frame(self):
        # todo make better condition
        if not self.root.input_frame.winfo_ismapped():
            self.root.input_frame.pack()
        self.pack_formulas_input()
        self.pack_fields_input()
        self.pack_filename_input()
        self.pack_output_directory()
        self.pack_training_property()


    def define_main_button_frame(self):
        self.root.main_buttons = tk.Frame(self.root, bg='green')

    def pack_main_button_frame(self):
        self.root.main_buttons.pack()
        self.draw_buttons()

    def draw_buttons(self):
        button_frame = self.root.main_buttons
        button_align = 'left'
        handler = self.handler
        handler.arguments = ["hardcoded"]
        self.root.run_button = tk.Button(self.root, text="Run Selected", command=self.call_handler_command)
        self.root.run_all_button = tk.Button(self.root, text="Run all")
        self.root.help_button = tk.Button(self.root, text="Help") #help="Display information about program and help guide")

        self.root.run_button.pack(in_=button_frame, side=button_align)
        self.root.run_all_button.pack(in_=button_frame, side=button_align)
        self.root.help_button.pack(in_=button_frame, side=button_align)

    def define_text_box(self):
        text_placement = tk.END
        self.root.text = tk.Text(self.root, 
                            background="black", 
                            foreground="yellow")
        print(self.handler.process)
        if self.handler.process:
            print("estamos LLEGANDO")
            stdout, stderr = self.handler.process.communicate()
            if stdout:
                for line in stdout:
                    self.text.insert(text_placement, line)
            if stderr:
                for line in stderr:
                    self.text.insert(text_placement, line)
    
    def pack_text_box(self):
        self.root.text.pack(expand=True)

    def define_arg_box(self):
        self.root.argbox = tk.Listbox(self.root,
                                      background="green",
                                      foreground="purple")
        self.root.argbox.insert(tk.END, "salchicha")

    def draw_arg_box(self):
        if self.arguments:
            self.root.argbox.pack()
        else:
            self.root.argbox.pack_forget()

    def call_handler_command(self):
        self.selected_argument = self.root.command_selector.get()
        command = self.selected_argument
        command_val = command_list[command]
        match command_val:
            case 1:
                self.download_db_delegate()
            case 2:
                pass
            case 3:
                pass
            case 4:
                pass
            case 5:
                pass
            case 6:
                pass
            case 7:
                pass
            case _:
                print("Invalid selection chosen, retry.")
                # TODO show this next to the button
        
    def download_db_delegate(self):
        # $formulas $fields $file_name
        handler = self.handler
        arguments = {
                    'formulas': self.formula_var.get(),
                    'fields': self.fields_var.get(),
                    'filename': self.filename_var.get(),
        }
        handler.download_db(arguments)

    def prepare_db_delegate(self):
        #$pkl_file_name $output_directory_name $training_property
        handler = self.handler
        arguments = {
            'filename': self.filename_var.get(),
            'output_dir': self.output_dir_var.get(),
            'training_property': self.training_prop_var.get(),
        }
        handler.prepare_db(arguments)


    def define_formulas_input(self):
        frame = self.root.input_frame
        frame.formulas_label = tk.Label(frame, text="Input Formulas:")
        self.formula_var = tk.StringVar()
        frame.formulas = ttk.Entry(frame, textvariable=self.formula_var)

    def pack_formulas_input(self):
        frame = self.root.input_frame  
        if command_list[self.selected_argument] == 1:
            frame.formulas_label.pack()
            frame.formulas.pack()
        else:
            frame.formulas_label.pack_forget()
            frame.formulas.pack_forget()

    def define_fields_input(self):
        frame = self.root.input_frame
        frame.fields_label = tk.Label(frame, text="Input Fields:")
        self.fields_var = tk.StringVar()
        frame.fields = ttk.Entry(frame, textvariable=self.fields_var)

    def pack_fields_input(self):
        frame = self.root.input_frame        
        if command_list[self.selected_argument] == 1:
            frame.fields_label.pack()
            frame.fields.pack()
        else:
            frame.fields_label.pack_forget()
            frame.fields.pack_forget()

    def define_filename_input(self):
        frame = self.root.input_frame
        frame.filename_label = tk.Label(frame, text="Input File Name:")
        self.filename_var = tk.StringVar()
        frame.filename = ttk.Entry(frame, textvariable=self.filename_var)

    def pack_filename_input(self):
        frame = self.root.input_frame 
        if command_list[self.selected_argument] in [1, 2]:
            frame.filename_label.pack()
            frame.filename.pack()
        else:
            frame.filename_label.pack_forget()
            frame.filename.pack_forget()

    def define_output_directory(self):
        frame = self.root.input_frame
        frame.output_dir_label = tk.Label(frame, text="Output Directory:")
        self.output_dir_var = tk.StringVar()
        frame.output_dir = ttk.Entry(frame, textvariable=self.filename_var)

    def pack_output_directory(self):
        frame = self.root.input_frame
        if command_list[self.selected_argument] == 2:
            frame.output_dir_label.pack()
            frame.output_dir.pack()
        else:
            frame.output_dir_label.pack_forget()
            frame.output_dir.pack_forget()

    def define_training_property(self):
        frame = self.root.input_frame
        frame.training_prop_label = tk.Label(frame, text="Training Property:")
        self.training_prop_var = tk.StringVar()
        frame.training_prop = ttk.Entry(frame, textvariable=self.training_prop_var)

    def pack_training_property(self):
        frame = self.root.input_frame
        if command_list[self.selected_argument] == 2:
            frame.training_prop_label.pack()
            frame.training_prop.pack()
        else:
            frame.training_prop_label.pack_forget()
            frame.training_prop.pack_forget()




# ayo fuck oop
gui = tk.Tk()
gui.title("Alignn GUI")
gui.geometry("720x720")

handler = AlignnGuiHandler()

function = GUI_functions(gui, handler)
function.refresh_app()

gui.mainloop()