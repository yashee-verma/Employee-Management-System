import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from mysql.connector import Error
import database
import employee_service as service

BG='#f1f5f9'; NAVY='#14243d'; BLUE='#2563eb'

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Employee Management System')
        self.geometry('1180x700'); self.minsize(900,600); self.configure(bg=BG)
        style=ttk.Style(self); style.theme_use('clam')
        style.configure('Treeview', rowheight=34, font=('Segoe UI',10), background='white', fieldbackground='white')
        style.configure('Treeview.Heading', font=('Segoe UI',10,'bold'), background='#e2e8f0', padding=8)
        style.configure('TButton', padding=8, font=('Segoe UI',10))
        style.configure('TEntry', padding=6)
        header=tk.Frame(self,bg=NAVY,padx=24,pady=20); header.pack(fill='x')
        tk.Label(header,text='Employee Management System',font=('Segoe UI',23,'bold'),bg=NAVY,fg='white').pack(anchor='w')
        tk.Label(header,text='PEOPLE OPERATIONS  /  EMPLOYEE DIRECTORY',bg=NAVY,fg='#a8bdd8',font=('Segoe UI',10)).pack(anchor='w')
        body=tk.Frame(self,bg=BG,padx=20,pady=16); body.pack(fill='both',expand=True)
        form=tk.Frame(body,bg='white',padx=18,pady=18); form.pack(side='left',fill='y',padx=(0,16))
        tk.Label(form,text='Add employee',bg='white',fg=NAVY,font=('Segoe UI',16,'bold')).pack(anchor='w',pady=(0,12))
        self.fields={}
        for label in ['Full name','Email','Department','Designation','Annual salary (INR)']:
            tk.Label(form,text=label,bg='white',fg=NAVY,font=('Segoe UI',10)).pack(anchor='w',pady=(8,3))
            entry=ttk.Entry(form,width=27); entry.pack(fill='x'); self.fields[label]=entry
        tk.Button(form,text='Add Employee',command=self.add,bg=BLUE,fg='white',relief='flat',pady=10,font=('Segoe UI',10,'bold')).pack(fill='x',pady=(20,6))
        ttk.Button(form,text='Clear form',command=self.clear).pack(fill='x')
        panel=tk.Frame(body,bg='white',padx=16,pady=16); panel.pack(side='left',fill='both',expand=True)
        self.count=tk.StringVar(value='Employee directory'); tk.Label(panel,textvariable=self.count,bg='white',fg=NAVY,font=('Segoe UI',16,'bold')).pack(anchor='w')
        toolbar=tk.Frame(panel,bg='white'); toolbar.pack(fill='x',pady=12)
        self.search=ttk.Entry(toolbar); self.search.pack(side='left',fill='x',expand=True); self.search.bind('<Return>',lambda e:self.refresh())
        ttk.Button(toolbar,text='Search',command=self.refresh).pack(side='left',padx=5)
        ttk.Button(toolbar,text='Display All',command=self.show_all).pack(side='left')
        table=tk.Frame(panel,bg='white'); table.pack(fill='both',expand=True)
        cols=('id','name','email','department','designation','salary')
        self.tree=ttk.Treeview(table,columns=cols,show='headings',selectmode='browse')
        for col,width in zip(cols,[45,125,180,115,130,110]):
            self.tree.heading(col,text=col.title()); self.tree.column(col,width=width,minwidth=40,anchor='e' if col=='salary' else 'w')
        y=ttk.Scrollbar(table,orient='vertical',command=self.tree.yview); x=ttk.Scrollbar(table,orient='horizontal',command=self.tree.xview)
        self.tree.configure(yscrollcommand=y.set,xscrollcommand=x.set); y.pack(side='right',fill='y'); x.pack(side='bottom',fill='x'); self.tree.pack(fill='both',expand=True)
        actions=tk.Frame(panel,bg='white'); actions.pack(fill='x',pady=(12,0))
        ttk.Button(actions,text='Promote Employee',command=self.promote).pack(side='left')
        ttk.Button(actions,text='Remove Employee',command=self.remove).pack(side='left',padx=8)
        self.status=tk.StringVar(value='Ready'); tk.Label(self,textvariable=self.status,bg=NAVY,fg='white',anchor='w',padx=20,pady=8).pack(fill='x',side='bottom')
        self.refresh()

    def run_action(self, action):
        try:
            action(); return True
        except ValueError as e:
            messagebox.showwarning('Validation',str(e),parent=self)
        except Error as e:
            msg='An employee with this email already exists.' if e.errno==1062 else f'Database operation failed (error {e.errno}). Check connection and database configuration.'
            messagebox.showerror('Database error',msg,parent=self)
        return False

    def refresh(self):
        def load():
            rows=service.display_employees(self.search.get())
            self.tree.delete(*self.tree.get_children())
            for row in rows:
                self.tree.insert('', 'end', values=tuple(row[k] for k in ('id','name','email','department','designation'))+(f"{row['salary']:,.2f}",))
            self.count.set(f'Employee directory  |  {len(rows)} shown'); self.status.set('Records loaded successfully')
        self.run_action(load)

    def show_all(self):
        self.search.delete(0,'end'); self.refresh()

    def clear(self):
        for entry in self.fields.values(): entry.delete(0,'end')

    def add(self):
        if self.run_action(lambda:service.add_employee(*(e.get() for e in self.fields.values()))):
            self.clear(); self.show_all(); messagebox.showinfo('Success','Employee added.',parent=self)

    def selected(self):
        selection=self.tree.selection()
        if not selection:
            messagebox.showwarning('Select employee','Select an employee from the table first.',parent=self); return None
        return self.tree.item(selection[0],'values')

    def remove(self):
        row=self.selected()
        if row and messagebox.askyesno('Confirm removal',f'Remove {row[1]} (ID {row[0]}) permanently?',parent=self):
            if self.run_action(lambda:service.remove_employee(int(row[0]))): self.refresh(); messagebox.showinfo('Success','Employee removed.',parent=self)

    def promote(self):
        row=self.selected()
        if not row: return
        designation=simpledialog.askstring('Promotion',f'New designation for {row[1]}:',initialvalue=row[4],parent=self)
        if designation is None: return
        increment=simpledialog.askstring('Promotion','Annual salary increment (INR):',parent=self)
        if increment is None: return
        if self.run_action(lambda:service.promote_employee(int(row[0]),designation,increment)):
            self.refresh(); messagebox.showinfo('Success','Employee promoted.',parent=self)

if __name__=='__main__':
    try:
        database.initialize()
    except (Error,ValueError) as e:
        root=tk.Tk(); root.withdraw(); messagebox.showerror('Startup failed','Could not initialize MySQL. Check .env, MySQL service and schema.sql.'); root.destroy(); raise SystemExit(1)
    App().mainloop()
