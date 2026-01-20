import { CommonModule } from '@angular/common';
import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Task } from '../task/task';
import { TaskService } from '../../service/task';

@Component({
  selector: 'app-task-list',
  imports: [CommonModule, FormsModule, Task],
  templateUrl: './task-list.html',
  styleUrl: './task-list.css',
})
export class TaskList {
  tasks: Task[] = [];
  newTaskTitle: string = '';

  constructor(private taskService: TaskService) {}

  ngOnInit() {
    this.loadTasks();
  }

  loadTasks() {
    this.taskService.getTasks().subscribe(res => this.tasks = res);
  }

  addTask() {
    if (!this.newTaskTitle.trim()) return;
    //@ts-ignore
    this.taskService.addTask({ title: this.newTaskTitle, completed: false })
      .subscribe(() => {
        this.newTaskTitle = '';
        this.loadTasks();
      });
  }

  handleDelete(id: number) {
    this.taskService.deleteTask(id).subscribe(() => this.loadTasks());
  }
}
