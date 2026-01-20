import { Component, Input, Output, EventEmitter } from '@angular/core';
import { CommonModule } from '@angular/common';

export interface Task {
  id: number;
  title: string;
  completed: boolean;
}

@Component({
  selector: 'app-task',
  imports: [CommonModule],
  templateUrl: './task.html',
  styleUrl: './task.css',
})
export class Task {
  @Input() task!: Task;
  @Output() delete = new EventEmitter<number>();

  onDeleteRequest() {
    this.delete.emit(this.task.id);
  }
}
