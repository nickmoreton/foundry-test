from django.test import TestCase
from django.urls import reverse, reverse_lazy

from .models import Task


class TaskListTests(TestCase):
    url = reverse_lazy('tasks:list')

    def test_empty_list(self):
        self.assertContains(self.client.get(self.url), 'No tasks yet.')

    def test_lists_tasks(self):
        Task.objects.create(title='Buy milk')
        self.assertContains(self.client.get(self.url), 'Buy milk')

    def test_add_task(self):
        response = self.client.post(self.url, {'title': 'Buy milk'})
        self.assertRedirects(response, self.url)
        task = Task.objects.get()
        self.assertEqual(task.title, 'Buy milk')
        self.assertFalse(task.is_done)

    def test_blank_title_is_rejected(self):
        response = self.client.post(self.url, {'title': '   '})
        self.assertContains(response, 'This field is required.')
        self.assertFalse(Task.objects.exists())


class TaskToggleTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(title='Buy milk')
        self.url = reverse('tasks:toggle', args=[self.task.pk])

    def test_toggles_done_and_back(self):
        for expected in (True, False):
            self.assertRedirects(self.client.post(self.url), reverse('tasks:list'))
            self.task.refresh_from_db()
            self.assertEqual(self.task.is_done, expected)

    def test_get_is_not_allowed(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.task.refresh_from_db()
        self.assertFalse(self.task.is_done)

    def test_missing_task_returns_404(self):
        response = self.client.post(reverse('tasks:toggle', args=[self.task.pk + 1]))
        self.assertEqual(response.status_code, 404)
